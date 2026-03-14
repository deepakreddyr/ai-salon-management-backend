from flask import Blueprint
from .controller import get_all, create_service
from app.middlewares.auth_middleware import login_required

services_bp = Blueprint('services', __name__)

@services_bp.route('', methods=['GET'])
@login_required
def get_services_route():
    return get_all()

@services_bp.route('', methods=['POST'])
@login_required
def create_service_route():
    return create_service()
