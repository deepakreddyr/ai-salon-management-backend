from app.extensions import supabase

def get_stores(organization_id):
    """
    Fetch stores for the organization.
    """
    if not organization_id:
        return []
    response = supabase.table("stores").select("*").eq("organization_id", organization_id).execute()
    
    stores_list = []
    for s in response.data:
        # Get staff count
        staff_resp = supabase.table("staff").select("id", count="exact").eq("store_id", s["id"]).execute()
        staff_count = staff_resp.count if staff_resp.count is not None else len(staff_resp.data)
        
        stores_list.append({
            "id": s["id"],
            "name": s["name"],
            "address": f"{s['address']}, {s['city']}",
            "hours": f"{s['opening_time']} - {s['closing_time']}",
            "staff": staff_count,
            "bookingsToday": 0, # Mocked
            "revenueToday": "$0" # Mocked
        })
        
    return stores_list
