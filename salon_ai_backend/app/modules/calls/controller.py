from flask import g
from app.utils.response import success_response, error_response
from .service import get_calls

def get_all():
    organization_id = getattr(g, 'organization_id', None)
    try:
        data = get_calls(organization_id)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)
