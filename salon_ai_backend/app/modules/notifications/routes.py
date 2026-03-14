from flask import Blueprint, g
from app.utils.response import success_response, error_response
from app.middlewares.auth_middleware import login_required
from .service import get_notifications

notifications_bp = Blueprint('notifications', __name__)

@notifications_bp.route('', methods=['GET'])
@login_required
def get_notifications_route():
    organization_id = getattr(g, 'organization_id', None)
    try:
        data = get_notifications(organization_id)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)
