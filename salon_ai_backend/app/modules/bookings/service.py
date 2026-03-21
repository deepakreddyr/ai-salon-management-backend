from app.extensions import supabase
from datetime import datetime

def get_bookings(organization_id):
    """
    Fetch bookings for the organization from Supabase.
    """
    if not organization_id:
        return []
        
    try:
        # Fetch bookings with inner joins to get names
        # Supabase Python SDK handles foreign keys using the select string syntax
        response = supabase.table('bookings').select(
            "id, booking_time, status, staff_id, customer_id, service_id, "
            "customers(name), "
            "services(name, duration_minutes), "
            "staff(name), "
            "stores(name)"
        ).eq('organization_id', organization_id).execute()
        
        bookings = response.data
        result = []
        
        day_mapping = {0: 1, 1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 7}
        
        for b in bookings:
            booking_time_str = b.get('booking_time')
            try:
                # Handle ISO 8601 strings returned by Supabase
                booking_time = datetime.fromisoformat(booking_time_str.replace('Z', '+00:00'))
            except Exception:
                booking_time = datetime.utcnow()
                
            customer_data = b.get('customers') or {}
            service_data = b.get('services') or {}
            staff_data = b.get('staff') or {}
            store_data = b.get('stores') or {}
            
            duration_minutes = service_data.get('duration_minutes') or 60
            
            result.append({
                "id": b.get('id'),
                "customer": customer_data.get('name', 'Unknown'),
                "customer_id": b.get('customer_id'),
                "service": service_data.get('name', 'Unknown Service'),
                "service_id": b.get('service_id'),
                "staff": staff_data.get('name', 'Unassigned'),
                "staff_id": b.get('staff_id'),
                "time": booking_time.strftime("%I:%M %p").lstrip('0'),
                "day": day_mapping.get(booking_time.weekday(), 1),
                "date": booking_time.strftime("%Y-%m-%d"),
                "duration": max(1, duration_minutes // 60),
                "duration_minutes": duration_minutes,
                "store": store_data.get('name', 'Main Store'),
                "status": b.get('status', 'confirmed')
            })
            
        return result
    except Exception as e:
        print(f"Error fetching bookings from Supabase: {e}")
        return []

def get_or_create(table_name, match_dict, insert_dict):
    """Helper to get or create a record using Supabase"""
    query = supabase.table(table_name).select('id')
    for k, v in match_dict.items():
        query = query.eq(k, v)
        
    response = query.execute()
    if response.data and len(response.data) > 0:
        return response.data[0]['id']
        
    insert_response = supabase.table(table_name).insert(insert_dict).execute()
    if insert_response.data and len(insert_response.data) > 0:
        return insert_response.data[0]['id']
    return None

def create_booking(organization_id, data):
    """
    Create a new booking and update customer stats.
    Supports multiple services.
    """
    if not organization_id:
        raise ValueError("organization_id is required")

    customer_id = data.get('customer_id')
    store_id = data.get('store_id')
    staff_id = data.get('staff_id')
    
    # Support both single and multiple services
    service_ids = data.get('service_ids', [])
    if not service_ids and data.get('service_id'):
        service_ids = [data.get('service_id')]
    
    missing = [k for k, v in {
        'customer_id': customer_id, 
        'store_id': store_id, 
        'staff_id': staff_id
    }.items() if not v]
    
    if not service_ids:
        missing.append('service_ids')
    
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")

    # Fetch services to calculate total price and duration
    services_resp = supabase.table('services').select('id, name, price, duration_minutes').in_('id', service_ids).execute()
    if not services_resp.data:
        raise ValueError("Invalid services selected")
    
    # Map by ID to maintain order if possible, though 'in_' doesn't guarantee it.
    # We'll use the order from service_ids provided by frontend.
    service_map = {s['id']: s for s in services_resp.data}
    ordered_services = [service_map[sid] for sid in service_ids if sid in service_map]
        
    total_price = sum([float(s.get('price', 0)) for s in ordered_services])

    from datetime import timezone, timedelta
    booking_date_time_str = data.get('booking_time')
    try:
        # Expected format: "YYYY-MM-DD HH:MM AM/PM"
        start_time = datetime.strptime(booking_date_time_str, "%Y-%m-%d %I:%M %p")
        # Ensure it's timezone-aware for comparison
        start_time = start_time.replace(tzinfo=timezone.utc)
    except ValueError:
        try:
             start_time = datetime.fromisoformat(booking_date_time_str.replace('Z', '+00:00'))
             if start_time.tzinfo is None:
                 start_time = start_time.replace(tzinfo=timezone.utc)
        except ValueError:
             start_time = datetime.utcnow().replace(tzinfo=timezone.utc)
    
    total_duration = sum([int(s.get('duration_minutes', 0)) for s in ordered_services])
    end_time = start_time + timedelta(minutes=total_duration)

    # Collision Check
    booking_date_only = start_time.strftime("%Y-%m-%d")
    # Fetch existing bookings for this staff on this day
    existing_resp = supabase.table('bookings').select(
        "id, booking_time, status, services(duration_minutes)"
    ).eq('staff_id', staff_id).neq('status', 'cancelled').execute()
    
    for ext in existing_resp.data:
        # Parse existing booking time (Supabase returns ISO with Z or offset)
        ext_time_str = ext['booking_time']
        ext_time = datetime.fromisoformat(ext_time_str.replace('Z', '+00:00'))
        
        # Only check same-day bookings
        if ext_time.strftime("%Y-%m-%d") != booking_date_only:
            continue
            
        # Access nested duration safely
        svc_data = ext.get('services')
        if isinstance(svc_data, list): # Handle edge case where select might return list
            ext_duration = svc_data[0].get('duration_minutes') if svc_data else 30
        else:
            ext_duration = svc_data.get('duration_minutes') if svc_data else 30
            
        ext_end = ext_time + timedelta(minutes=ext_duration)
        
        # Simple overlap logic: (StartA < EndB) and (EndA > StartB)
        if start_time < ext_end and end_time > ext_time:
            raise ValueError(f"Staff is already booked from {ext_time.strftime('%I:%M %p')} to {ext_end.strftime('%I:%M %p')}")

    # Create sequential bookings
    created_ids = []
    current_time = start_time
    
    for i, svc in enumerate(ordered_services):
        booking_data = {
            'organization_id': organization_id,
            'store_id': store_id,
            'customer_id': customer_id,
            'staff_id': staff_id,
            'service_id': svc['id'], 
            'booking_time': current_time.isoformat(),
            'status': data.get('status', 'confirmed'),
            'notes': data.get('notes', '') + (f" (Multi-service {i+1}/{len(ordered_services)})" if len(ordered_services) > 1 else ""),
            'source': data.get('source', 'manual')
        }
        
        resp = supabase.table('bookings').insert(booking_data).execute()
        if resp.data:
            created_ids.append(resp.data[0]['id'])
            # Advance time for next service
            duration = int(svc.get('duration_minutes', 0))
            current_time += timedelta(minutes=duration)
    
    if not created_ids:
        raise Exception("Failed to create bookings in Supabase")

    # Update Customer Stats (Once per appointment)
    try:
        cust_resp = supabase.table('customers').select('total_visits, total_spent').eq('id', customer_id).execute()
        if cust_resp.data:
            current = cust_resp.data[0]
            new_visits = (current.get('total_visits') or 0) + 1
            new_spent = float(current.get('total_spent') or 0) + total_price
            
            supabase.table('customers').update({
                'total_visits': new_visits,
                'total_spent': new_spent
            }).eq('id', customer_id).execute()
    except Exception as e:
        print(f"Warning: Failed to update customer stats: {e}")
        
    return {
        "message": "Booking created successfully", 
        "ids": created_ids,
        "total_price": total_price,
        "count": len(created_ids)
    }

