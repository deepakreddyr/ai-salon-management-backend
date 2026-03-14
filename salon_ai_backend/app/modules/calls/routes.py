from flask import Blueprint
from .controller import get_all
from app.middlewares.auth_middleware import login_required

calls_bp = Blueprint('calls', __name__)

@calls_bp.route('', methods=['GET'])
@login_required
def get_calls_route():
    return get_all()
