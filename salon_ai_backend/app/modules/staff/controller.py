from flask import request
from app.utils.response import success_response, error_response
from .service import get_staff, get_staff_by_id, create_staff, update_staff, delete_staff

def list_staff():
    filters = request.args.to_dict()
    staff_list = get_staff(filters)
    return success_response(data=staff_list)

def get_staff_member(staff_id):
    staff = get_staff_by_id(staff_id)
    if staff:
        return success_response(data=staff)
    return error_response("Staff member not found", 404)

def create():
    data = request.get_json()
    staff = create_staff(data)
    return success_response(data=staff, status_code=201)

def update(staff_id):
    data = request.get_json()
    staff = update_staff(staff_id, data)
    return success_response(data=staff)

def delete(staff_id):
    delete_staff(staff_id)
    return success_response(message="Staff member deleted successfully")
