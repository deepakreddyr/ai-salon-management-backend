from flask import g
from app.utils.response import success_response, error_response
from .service import get_dashboard_summary

def get_summary():
    organization_id = getattr(g, 'organization_id', None)
    try:
        data = get_dashboard_summary(organization_id)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)
