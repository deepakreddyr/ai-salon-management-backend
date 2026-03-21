from flask import g, request
from app.utils.response import success_response, error_response
from .service import get_stores
from app.extensions import supabase

def get_all():
    organization_id = getattr(g, 'organization_id', None)
    try:
        data = get_stores(organization_id)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)

def create_store():
    organization_id = getattr(g, 'organization_id', None)
    if not organization_id:
        return error_response("Unauthorized: No organization found", 401)
    
    data = request.get_json()
    try:
        # Prepare data for Supabase
        store_data = {
            "organization_id": organization_id,
            "name": data.get("name"),
            "address": data.get("address"),
            "city": data.get("city"),
            "state": data.get("state"),
            "country": data.get("country"),
            "phone": data.get("phone"),
            "opening_time": data.get("opening_time"),
            "closing_time": data.get("closing_time")
        }
        
        response = supabase.table("stores").insert(store_data).execute()
        
        if not response.data:
            return error_response("Failed to create store", 500)
            
        return success_response(data=response.data[0], status_code=201)
    except Exception as e:
        return error_response(str(e), 500)

def link_service():
    data = request.get_json()
    try:
        assignment_data = {
            "store_id": data.get("store_id"),
            "service_id": data.get("service_id")
        }
        
        response = supabase.table("store_services").insert(assignment_data).execute()
        
        if not response.data:
            return error_response("Failed to link service to store", 500)
            
        return success_response(data=response.data[0], status_code=201)
    except Exception as e:
        return error_response(str(e), 500)
