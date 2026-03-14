from app.extensions import supabase

def get_services(organization_id):
    """
    Fetch services for the organization.
    """
    if not organization_id:
        return []
        
    response = supabase.table("services").select("*").eq("organization_id", organization_id).execute()
    return response.data
