from flask import Blueprint
from .controller import list_calls, get_call, create
from app.middlewares.auth_middleware import login_required

calls_bp = Blueprint('calls', __name__)

@calls_bp.route('', methods=['GET'])
@login_required
def list_calls_route():
    return list_calls()

@calls_bp.route('/<call_id>', methods=['GET'])
@login_required
def get_call_route(call_id):
    return get_call(call_id)

@calls_bp.route('', methods=['POST'])
@login_required
def create_call_route():
    return create()
