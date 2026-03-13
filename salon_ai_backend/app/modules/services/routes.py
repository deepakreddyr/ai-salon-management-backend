from flask import Blueprint
from .controller import list_services, get_service, create, update, delete
from app.middlewares.auth_middleware import login_required

services_bp = Blueprint('services', __name__)

@services_bp.route('', methods=['GET'])
@login_required
def list_services_route():
    return list_services()

@services_bp.route('/<service_id>', methods=['GET'])
@login_required
def get_service_route(service_id):
    return get_service(service_id)

@services_bp.route('', methods=['POST'])
@login_required
def create_service_route():
    return create()

@services_bp.route('/<service_id>', methods=['PUT'])
@login_required
def update_service_route(service_id):
    return update(service_id)

@services_bp.route('/<service_id>', methods=['DELETE'])
@login_required
def delete_service_route(service_id):
    return delete(service_id)
