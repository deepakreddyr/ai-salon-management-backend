from app.extensions import supabase

def get_services(organization_id):
    """
    Fetch services for the organization.
    """
    if not organization_id:
        return []
        
    response = supabase.table("services").select("*").eq("organization_id", organization_id).execute()
    
    services_list = []
    for s in response.data:
        # Get assigned staff names
        staff_resp = supabase.table("staff_services").select("staff(name)").eq("service_id", s["id"]).execute()
        staff_names = list(set([st["staff"]["name"] for st in staff_resp.data if st.get("staff")]))
        
        # Get assigned store names and IDs
        stores_resp = supabase.table("store_services").select("store_id, stores(name)").eq("service_id", s["id"]).execute()
        store_names = list(set([st["stores"]["name"] for st in stores_resp.data if st.get("stores")]))
        store_ids = list(set([st["store_id"] for st in stores_resp.data]))
        
        services_list.append({
            "id": s["id"],
            "name": s["name"],
            "description": s["description"],
            "duration": f"{s['duration_minutes']} min",
            "duration_minutes": s['duration_minutes'],
            "price": f"${s['price']}",
            "staff": staff_names,
            "stores": store_names,
            "store_ids": store_ids,
            "popular": False # Mocked
        })
        
    return services_list
