from flask import g, request
from app.utils.response import success_response, error_response
from .service import get_bookings, create_booking

def get_all():
    organization_id = getattr(g, 'organization_id', None)
    try:
        data = get_bookings(organization_id)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)

def create():
    organization_id = getattr(g, 'organization_id', None)
    data = request.json
    try:
        result = create_booking(organization_id, data)
        return success_response(data=result, message="Booking created", status_code=201)
    except ValueError as e:
        return error_response(str(e), 400)
    except Exception as e:
        return error_response(str(e), 500)
