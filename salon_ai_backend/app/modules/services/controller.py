from flask import request
from app.utils.response import success_response, error_response
from .service import get_services, get_service_by_id, create_service, update_service, delete_service

def list_services():
    filters = request.args.to_dict()
    services = get_services(filters)
    return success_response(data=services)

def get_service(service_id):
    service = get_service_by_id(service_id)
    if service:
        return success_response(data=service)
    return error_response("Service not found", 404)

def create():
    data = request.get_json()
    service = create_service(data)
    return success_response(data=service, status_code=201)

def update(service_id):
    data = request.get_json()
    service = update_service(service_id, data)
    return success_response(data=service)

def delete(service_id):
    delete_service(service_id)
    return success_response(message="Service deleted successfully")
