from app.extensions import supabase
from datetime import datetime
import json


def get_calls(organization_id):
    """
    Fetch recent AI call logs from the database, enriched with transcript and customer data.
    """
    if not organization_id:
        return []

    response = (
        supabase.table("call_logs")
        .select(
            "*, "
            "call_transcripts(*), "
            "customers(name, phone, email), "
            "stores(name)"
        )
        .eq("organization_id", organization_id)
        .order("created_at", desc=True)
        .limit(50)
        .execute()
    )

    calls = []
    for log in response.data:
        transcript_list = log.get("call_transcripts") or []
        transcript = transcript_list[0] if transcript_list else {}

        customer = log.get("customers") or {}
        store = log.get("stores") or {}

        # Format duration
        raw_duration = log.get("call_duration", 0) or 0
        total_seconds = int(float(raw_duration))
        mins = total_seconds // 60
        secs = total_seconds % 60
        duration_str = f"{mins}m {secs}s" if mins > 0 else f"{secs}s"

        # Format date
        created_at = log.get("created_at", "")
        try:
            dt = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
            date_str = dt.strftime("%b %d, %Y %I:%M %p")
        except Exception:
            date_str = created_at

        calls.append({
            "id": str(log["id"]),
            "phone": log.get("phone", ""),
            "customer_name": customer.get("name") or "Unknown Caller",
            "customer_email": customer.get("email") or "",
            "customer_id": log.get("customer_id"),
            "store": store.get("name") or "",
            "store_id": log.get("store_id"),
            "type": "inbound",
            "duration": duration_str,
            "call_status": log.get("call_status", ""),
            "time": date_str,
            "intent": transcript.get("detected_intent") or "Unknown",
            "summary": transcript.get("summary") or "",
            "transcript": transcript.get("transcript") or "",
            "recording_url": log.get("recording_url") or "",
            "booking_created": log.get("booking_created", False),
            "booking_id": str(log["booking_id"]) if log.get("booking_id") else None,
            "agent_name": log.get("agent_name") or "",
            "disconnection_reason": log.get("disconnection_reason") or "",
            # from transcript
            "customer_name_from_ai": transcript.get("customer_name") or "",
            "stylist_name": transcript.get("stylist_name") or "",
            "service_requested": transcript.get("service_requested") or "",
            "appointment_time": transcript.get("appointment_time") or "",
            "key_points": transcript.get("key_points") or [],
            "action_items": transcript.get("action_items") or [],
        })

    return calls


def normalize_phone(phone):
    """
    Remove leading '+', spaces, and non-numeric characters to match database storage format.
    """
    if not phone:
        return phone
    phone = phone.replace('+', '').replace(' ', '')
    return phone


def find_store_by_phone(phone_raw):
    """
    Look up store (and its org) directly from stores.phone.
    Tries exact match, then with '91' prefix added/removed for Indian numbers.
    Returns (org_id, store_id) or (None, None).
    """
    normalized = normalize_phone(phone_raw)
    possible_formats = [normalized]

    # Also try adding/removing Indian country code
    if len(normalized) == 10:
        possible_formats.append(f"91{normalized}")
    elif len(normalized) == 12 and normalized.startswith('91'):
        possible_formats.append(normalized[2:])
    # Also try with '+' prefix kept in DB
    possible_formats.append(phone_raw)

    for fmt in possible_formats:
        store_resp = (
            supabase.table("stores")
            .select("id, organization_id")
            .eq("phone", fmt)
            .execute()
        )
        if store_resp.data:
            row = store_resp.data[0]
            return row["organization_id"], row["id"]

    return None, None


def handle_ringg_webhook(payload):
    """
    Process webhook data from Ring AI.
    Handles call_completed, client_analysis_completed, and platform_analysis_completed events.
    """
    event_type = payload.get("event_type")
    to_number_raw = payload.get("to_number")
    from_number_raw = payload.get("from_number")
    provider_call_id = payload.get("call_id")

    if not to_number_raw:
        return {"error": "Missing to_number"}

    to_number = normalize_phone(to_number_raw)

    # 1. Identify Store & Organisation via store phone
    org_id, store_id = find_store_by_phone(to_number_raw)
    if not org_id:
        return {"error": f"Store not found for number {to_number_raw}"}

    # 2. Identify/Create Customer from caller's number
    customer_phone_raw = from_number_raw or payload.get("custom_args_values", {}).get("mobile_number")
    customer_phone = normalize_phone(customer_phone_raw)
    customer_id = None

    if customer_phone:
        cust_resp = (
            supabase.table("customers")
            .select("id, name")
            .eq("phone", customer_phone)
            .eq("organization_id", org_id)
            .execute()
        )
        if cust_resp.data:
            customer_id = cust_resp.data[0]["id"]
        else:
            new_cust = supabase.table("customers").insert({
                "organization_id": org_id,
                "phone": customer_phone,
                "name": "Unknown Caller"
            }).execute()
            if new_cust.data:
                customer_id = new_cust.data[0]["id"]
                print(f"Created new customer: {customer_id}")

    # 3. Dispatch to specific handler
    if event_type == "call_completed":
        return _handle_call_completed(payload, org_id, store_id, customer_id)
    elif event_type == "client_analysis_completed":
        return _handle_client_analysis(payload, provider_call_id, org_id, store_id, customer_id)
    elif event_type == "platform_analysis_completed":
        return _handle_platform_analysis(payload, provider_call_id)

    return {"status": "ignored", "event_type": event_type}


def _handle_call_completed(payload, org_id, store_id, customer_id):
    # Create Call Session
    session = supabase.table("call_sessions").insert({
        "organization_id": org_id,
        "store_id": store_id,
        "phone": payload.get("from_number"),
        "session_status": payload.get("status"),
        "started_at": payload.get("called_on"),
        "ended_at": payload.get("created_at")
    }).execute()
    print(f"Inserted call_sessions")

    session_id = session.data[0]["id"] if session.data else None

    # Create Call Log
    raw_duration = payload.get("call_duration", 0) or 0
    log_data = {
        "session_id": session_id,
        "organization_id": org_id,
        "store_id": store_id,
        "customer_id": customer_id,
        "phone": payload.get("from_number"),
        "call_duration": int(float(raw_duration)),
        "call_status": payload.get("status"),
        "provider_call_id": payload.get("call_id"),
        "call_cost": payload.get("call_cost"),
        "overall_latency": payload.get("overall_latency_seconds"),
        "first_utterance_latency": payload.get("first_utterance_seconds"),
        "agent_id": payload.get("agent_id"),
        "agent_name": payload.get("agent_name"),
        "recording_url": payload.get("recording_url"),
        "booking_created": False
    }

    log_resp = supabase.table("call_logs").insert(log_data).execute()
    print(f"Inserted call_logs")
    call_log_id = log_resp.data[0]["id"] if log_resp.data else None

    # Store full transcript text
    transcript_list = payload.get("transcript", [])
    full_transcript_text = "\n".join([
        f"{'Bot' if 'bot' in m else 'User'}: {m.get('bot') or m.get('user')}"
        for m in transcript_list
    ])

    if call_log_id:
        supabase.table("call_transcripts").insert({
            "call_id": call_log_id,
            "transcript": full_transcript_text
        }).execute()
        print(f"Inserted call_transcripts")

        # Store per-message conversation
        if session_id:
            msg_payloads = []
            for m in transcript_list:
                role = "assistant" if "bot" in m else "user"
                msg_payloads.append({
                    "session_id": session_id,
                    "role": role,
                    "message": m.get("bot") or m.get("user"),
                    "created_at": m.get("timestamp")
                })
            if msg_payloads:
                supabase.table("conversation_messages").insert(msg_payloads).execute()
                print(f"Inserted conversation_messages ({len(msg_payloads)} msgs)")

    return {"status": "success", "call_log_id": str(call_log_id) if call_log_id else None}


def _handle_client_analysis(payload, provider_call_id, org_id=None, store_id=None, customer_id_fallback=None):
    analysis = payload.get("analysis_data", {})

    # Find the existing call log for this call
    call_log = (
        supabase.table("call_logs")
        .select("id, customer_id, organization_id, store_id")
        .eq("provider_call_id", provider_call_id)
        .execute()
    )
    if not call_log.data:
        return {"error": "Call log not found for analysis"}

    call_id = call_log.data[0]["id"]
    customer_id = call_log.data[0]["customer_id"] or customer_id_fallback
    log_org_id = call_log.data[0]["organization_id"] or org_id
    log_store_id = call_log.data[0]["store_id"] or store_id

    # Update call_transcripts with analysis fields
    supabase.table("call_transcripts").update({
        "summary": analysis.get("call_summary"),
        "customer_name": analysis.get("customer_name"),
        "stylist_name": analysis.get("stylist_name"),
        "service_requested": analysis.get("service_requested"),
        "appointment_time": analysis.get("appointment_time"),
        "detected_intent": analysis.get("booking_status")
    }).eq("call_id", call_id).execute()
    print(f"Updated call_transcripts with client analysis")

    # Update customer name if captured by AI
    cust_name = analysis.get("customer_name")
    if customer_id and cust_name and cust_name != "Unknown Caller":
        supabase.table("customers").update({
            "name": cust_name
        }).eq("id", customer_id).execute()
        print(f"Updated customer name to: {cust_name}")

    # --- AUTO BOOKING LOGIC ---
    booking_status = analysis.get("booking_status", "").lower().strip()
    booking_time = analysis.get("appointment_time")

    if booking_status in ["confirmed", "booked", "booking"] and booking_time and customer_id:
        stylist_name = analysis.get("stylist_name", "")
        service_name = analysis.get("service_requested", "")

        staff_id = None
        service_id = None

        # Resolve staff by name (fuzzy match within the store)
        if stylist_name and log_store_id:
            staff_resp = (
                supabase.table("staff")
                .select("id")
                .eq("store_id", log_store_id)
                .ilike("name", f"%{stylist_name}%")
                .execute()
            )
            if staff_resp.data:
                staff_id = staff_resp.data[0]["id"]

        # Resolve service by name (fuzzy match within the org)
        if service_name and log_org_id:
            service_resp = (
                supabase.table("services")
                .select("id")
                .eq("organization_id", log_org_id)
                .ilike("name", f"%{service_name}%")
                .execute()
            )
            if service_resp.data:
                service_id = service_resp.data[0]["id"]

        # Create booking — require staff and service; customer is mandatory
        if staff_id and service_id:
            try:
                from app.modules.bookings.service import create_booking
                booking_data = {
                    "customer_id": customer_id,
                    "store_id": log_store_id,
                    "staff_id": staff_id,
                    "service_id": service_id,
                    "booking_time": booking_time,
                    "status": "confirmed",
                    "source": "ai_call",
                    "notes": f"Auto-booked from Ring AI call ({provider_call_id})"
                }
                booking_result = create_booking(log_org_id, booking_data)
                new_booking_id = booking_result.get("ids", [None])[0]

                if new_booking_id:
                    # Mark call log as having produced a booking
                    supabase.table("call_logs").update({
                        "booking_created": True,
                        "booking_id": new_booking_id
                    }).eq("id", call_id).execute()
                    print(f"Auto-created booking: {new_booking_id}")
            except Exception as e:
                print(f"Error auto-creating booking: {str(e)}")
        else:
            print(
                f"Booking skipped — could not resolve staff ({stylist_name!r} -> {staff_id}) "
                f"or service ({service_name!r} -> {service_id})"
            )

    return {"status": "success", "updated_call_id": str(call_id)}


def _handle_platform_analysis(payload, provider_call_id):
    analysis = payload.get("analysis_data", {})

    call_log = (
        supabase.table("call_logs")
        .select("id")
        .eq("provider_call_id", provider_call_id)
        .execute()
    )
    if not call_log.data:
        return {"error": "Call log not found for platform analysis"}

    call_id = call_log.data[0]["id"]

    # Update disconnection reason in call_logs
    supabase.table("call_logs").update({
        "disconnection_reason": analysis.get("call_disconnect_reason")
    }).eq("id", call_id).execute()
    print(f"Updated call_logs with disconnection reason")

    # Update call_transcripts with platform analysis
    supabase.table("call_transcripts").update({
        "classification": analysis.get("classification"),
        "callback_requested": analysis.get("callback_requested"),
        "key_points": analysis.get("key_points"),
        "action_items": analysis.get("action_items")
    }).eq("call_id", call_id).execute()
    print(f"Updated call_transcripts with platform analysis")

    return {"status": "success", "updated_call_id": str(call_id)}


def get_booking_availability(to_number_raw):
    """
    Returns store hours, services, and staff availability for the next 7 days.
    Looks up the store directly from stores.phone (not org phone).
    """
    from datetime import datetime, timedelta

    # Look up store by its own phone number
    org_id, initial_store_id = find_store_by_phone(to_number_raw)
    if not org_id:
        raise Exception(f"Store not found for number {to_number_raw}")

    # Return availability for that specific store only (the one that was called)
    stores_resp = supabase.table("stores").select("*").eq("id", initial_store_id).execute()
    stores_list = stores_resp.data

    if not stores_list:
        raise Exception("Store not found")

    # Organisation-level services (available at all stores)
    org_services_resp = supabase.table("services").select("*").eq("organization_id", org_id).execute()
    org_services = []
    for srv in org_services_resp.data:
        clean_srv = {k: v for k, v in srv.items() if k not in ["id", "created_at", "organization_id"]}
        org_services.append(clean_srv)

    now = datetime.utcnow()
    end_date = now + timedelta(days=7)
    day_map = {
        0: "Sunday", 1: "Monday", 2: "Tuesday", 3: "Wednesday",
        4: "Thursday", 5: "Friday", 6: "Saturday"
    }

    result_stores = []

    for store in stores_list:
        store_id = store["id"]

        # Store-specific services
        store_services_resp = (
            supabase.table("store_services")
            .select("services(*)")
            .eq("store_id", store_id)
            .execute()
        )
        store_specific_services = []
        for item in store_services_resp.data:
            if item.get("services"):
                srv = item["services"]
                clean_srv = {k: v for k, v in srv.items() if k not in ["id", "created_at", "organization_id"]}
                store_specific_services.append(clean_srv)

        # Active staff for this store
        staff_resp = (
            supabase.table("staff")
            .select("*")
            .eq("store_id", store_id)
            .eq("is_active", True)
            .execute()
        )
        staff_list = staff_resp.data
        staff_ids = [s["id"] for s in staff_list]

        staff_data = []
        if staff_ids:
            staff_avail_resp = (
                supabase.table("staff_availability")
                .select("*")
                .in_("staff_id", staff_ids)
                .execute()
            )
            staff_avail = staff_avail_resp.data

            staff_services_resp = (
                supabase.table("staff_services")
                .select("staff_id, services(*)")
                .in_("staff_id", staff_ids)
                .execute()
            )
            staff_services = staff_services_resp.data

            bookings_resp = (
                supabase.table("bookings")
                .select("*")
                .eq("store_id", store_id)
                .gte("booking_time", now.isoformat())
                .lte("booking_time", end_date.isoformat())
                .execute()
            )
            bookings = bookings_resp.data

            for s in staff_list:
                schedule = [a for a in staff_avail if a["staff_id"] == s["id"]]

                services = []
                for ss in staff_services:
                    if ss["staff_id"] == s["id"] and ss.get("services"):
                        srv = ss["services"]
                        clean_srv = {k: v for k, v in srv.items() if k not in ["id", "created_at", "organization_id"]}
                        services.append(clean_srv)

                staff_bookings = [b for b in bookings if b["staff_id"] == s["id"]]

                staff_data.append({
                    "name": s["name"],
                    "role": s["role"],
                    "services": services,
                    "weekly_schedule": [
                        {
                            "day": day_map.get(a["weekday"], str(a["weekday"])),
                            "start": a["start_time"],
                            "end": a["end_time"]
                        } for a in schedule
                    ],
                    "existing_bookings": [
                        {
                            "time": b["booking_time"],
                            "status": b["status"]
                        } for b in staff_bookings
                    ]
                })

        result_stores.append({
            "name": store["name"],
            "opening_time": store["opening_time"],
            "closing_time": store["closing_time"],
            "timezone": "Asia/Kolkata",
            "services": store_specific_services,
            "staff": staff_data
        })

    return {
        "services": org_services,
        "availability_window": {
            "start": now.isoformat(),
            "end": end_date.isoformat()
        },
        "stores": result_stores
    }
