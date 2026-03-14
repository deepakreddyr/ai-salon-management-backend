from app.extensions import supabase

def get_stores(organization_id):
    """
    Fetch stores for the organization.
    """
    if not organization_id:
        return []
    response = supabase.table("stores").select("*").eq("organization_id", organization_id).execute()
    return response.data
