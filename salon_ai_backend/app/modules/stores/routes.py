from flask import Blueprint
from .controller import get_all, create_store
from app.middlewares.auth_middleware import login_required

stores_bp = Blueprint('stores', __name__)

@stores_bp.route('', methods=['GET'])
@login_required
def get_stores_route():
    return get_all()

@stores_bp.route('', methods=['POST'])
@login_required
def create_store_route():
    return create_store()

store_services_bp = Blueprint('store_services', __name__)

@store_services_bp.route('', methods=['POST'])
@login_required
def link_service_route():
    from .controller import link_service
    return link_service()
