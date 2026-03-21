from flask import g, request
from app.utils.response import success_response, error_response
from .service import get_customers, create_customer, lookup_by_phone

def get_all():
    organization_id = getattr(g, 'organization_id', None)
    try:
        data = get_customers(organization_id)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)

def lookup():
    organization_id = getattr(g, 'organization_id', None)
    phone = request.args.get('phone')
    if not phone:
        return error_response("Phone number is required", 400)
    try:
        data = lookup_by_phone(organization_id, phone)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)

def create():
    organization_id = getattr(g, 'organization_id', None)
    data = request.json
    try:
        result = create_customer(organization_id, data)
        return success_response(data=result, message="Customer created", status_code=201)
    except Exception as e:
        return error_response(str(e), 500)
