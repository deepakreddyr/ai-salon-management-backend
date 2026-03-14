from flask import g, request
from app.utils.response import success_response, error_response
from .service import get_services
from app.extensions import supabase

def get_all():
    organization_id = getattr(g, 'organization_id', None)
    try:
        data = get_services(organization_id)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)

def create_service():
    organization_id = getattr(g, 'organization_id', None)
    if not organization_id:
        return error_response("Unauthorized: No organization found", 401)
    
    data = request.get_json()
    try:
        service_data = {
            "organization_id": organization_id,
            "name": data.get("name"),
            "description": data.get("description"),
            "duration_minutes": data.get("duration_minutes"),
            "price": data.get("price")
        }
        
        response = supabase.table("services").insert(service_data).execute()
        
        if not response.data:
            return error_response("Failed to create service", 500)
            
        return success_response(data=response.data[0], status_code=201)
    except Exception as e:
        return error_response(str(e), 500)
