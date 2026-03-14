from flask import Blueprint
from .controller import get_summary
from app.middlewares.auth_middleware import login_required

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/summary', methods=['GET'])
@login_required
def dashboard_summary():
    return get_summary()
