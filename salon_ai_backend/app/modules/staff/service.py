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
        
    response = supabase.table("staff").select("*").in_("store_id", store_ids).execute()
    return response.data
