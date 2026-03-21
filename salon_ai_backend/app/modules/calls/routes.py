from flask import Blueprint
from .controller import get_all, ringg_webhook
from app.middlewares.auth_middleware import login_required

calls_bp = Blueprint('calls', __name__)

@calls_bp.route('', methods=['GET'])
@login_required
def get_calls_route():
    return get_all()

@calls_bp.route('/webhook/ringg', methods=['POST','GET'])
def ringg_webhook_route():
    return ringg_webhook()

@calls_bp.route('/webhook/ringg/availability', methods=['GET'])
def get_availability_route():
    from flask import request
    # Ring AI sends the number in 'mobile' header or 'to_number' query param
    to_number = request.args.get('to_number') or request.headers.get('mobile')
    
    if not to_number:
        from app.utils.response import error_response
        return error_response("Missing to_number query parameter or mobile header", 400)
    
    from .controller import get_availability
    return get_availability(to_number)
