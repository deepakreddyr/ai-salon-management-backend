from flask import Blueprint, g
from app.utils.response import success_response, error_response
from app.middlewares.auth_middleware import login_required
from .service import get_insights

ai_insights_bp = Blueprint('ai_insights', __name__)

@ai_insights_bp.route('', methods=['GET'])
@login_required
def get_insights_route():
    organization_id = getattr(g, 'organization_id', None)
    try:
        data = get_insights(organization_id)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)
