from app.extensions import supabase

def get_customers(organization_id):
    """
    Fetch customers for the organization from Supabase.
    """
    if not organization_id:
        return []
        
    response = supabase.table('customers').select('*').eq('organization_id', organization_id).execute()
    return response.data

def lookup_by_phone(organization_id, phone):
    """
    Lookup a customer by phone within an organization.
    """
    if not organization_id or not phone:
        return None
        
    response = supabase.table('customers').select('*').eq('organization_id', organization_id).eq('phone', phone).execute()
    if response.data and len(response.data) > 0:
        return response.data[0]
    return None

def create_customer(organization_id, data):
    """
    Create a new customer in Supabase.
    """
    if not organization_id:
        raise ValueError("organization_id is required")
        
    customer_data = {
        "organization_id": organization_id,
        "name": data.get("name"),
        "phone": data.get("phone"),
        "email": data.get("email")
    }
    
    response = supabase.table('customers').insert(customer_data).execute()
    if not response.data:
        raise Exception("Failed to create customer")
        
    return response.data[0]
