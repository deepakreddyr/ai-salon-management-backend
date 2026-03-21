from app.extensions import supabase

def get_staff(organization_id):
    """
    Fetch staff for the organization.
    """
    if not organization_id:
        return []
    
    # We need to filter staff by stores that belong to this organization
    stores_resp = supabase.table("stores").select("id").eq("organization_id", organization_id).execute()
    store_ids = [s["id"] for s in stores_resp.data]
    
    if not store_ids:
        return []
        
    response = supabase.table("staff").select("*, stores(name)").in_("store_id", store_ids).execute()
    
    staff_list = []
    for s in response.data:
        # Get assigned services
        services_resp = supabase.table("staff_services").select("services(id, name)").eq("staff_id", s["id"]).execute()
        
        # Use a dict to deduplicate by ID efficiently if needed, but set on name/id pairs works too
        seen_services = {}
        for svc in services_resp.data:
            if svc.get("services"):
                id = svc["services"]["id"]
                name = svc["services"]["name"]
                seen_services[id] = name
                
        service_objects = [{"id": k, "name": v} for k, v in seen_services.items()]
        
        staff_list.append({
            "id": s["id"],
            "name": s["name"],
            "role": s["role"],
            "store_id": s["store_id"],
            "store": s["stores"]["name"] if s.get("stores") else "Main Store",
            "services": [o["name"] for o in service_objects], # Keep names for simple UI
            "service_ids": [o["id"] for o in service_objects], # Add IDs for logic
            "bookings": 0, # Mocked for now
            "revenue": "$0", # Mocked for now
            "rating": 5.0 # Mocked for now
        })
        
    return staff_list
