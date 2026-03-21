from flask import g, request
from app.utils.response import success_response, error_response
from .service import get_staff
from app.extensions import supabase

def get_all():
    organization_id = getattr(g, 'organization_id', None)
    try:
        data = get_staff(organization_id)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)

def create_staff():
    data = request.get_json()
    try:
        staff_data = {
            "store_id": data.get("store_id"),
            "name": data.get("name"),
            "role": data.get("role"),
            "phone": data.get("phone"),
            "email": data.get("email"),
            "is_active": True
        }
        
        response = supabase.table("staff").insert(staff_data).execute()
        
        if not response.data:
            return error_response("Failed to create staff", 500)
            
        return success_response(data=response.data[0], status_code=201)
    except Exception as e:
        return error_response(str(e), 500)

def assign_service():
    data = request.get_json()
    try:
        assignment_data = {
            "staff_id": data.get("staff_id"),
            "service_id": data.get("service_id")
        }
        
        response = supabase.table("staff_services").insert(assignment_data).execute()
        
        if not response.data:
            return error_response("Failed to assign service", 500)
            
        return success_response(data=response.data[0], status_code=201)
    except Exception as e:
        return error_response(str(e), 500)

def set_availability():
    data = request.get_json()
    try:
        availability_data = {
            "staff_id": data.get("staff_id"),
            "weekday": data.get("weekday"),
            "start_time": data.get("start_time"),
            "end_time": data.get("end_time")
        }
        
        response = supabase.table("staff_availability").insert(availability_data).execute()
        
        if not response.data:
            return error_response("Failed to set availability", 500)
            
        return success_response(data=response.data[0], status_code=201)
    except Exception as e:
        return error_response(str(e), 500)

def get_availability():
    staff_id = request.args.get('staff_id')
    try:
        query = supabase.table("staff_availability").select("*")
        if staff_id:
            query = query.eq("staff_id", staff_id)
        
        response = query.execute()
        return success_response(data=response.data)
    except Exception as e:
        return error_response(str(e), 500)
