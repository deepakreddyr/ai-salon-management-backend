from flask import Blueprint
from .controller import list_stores, get_store, create, update, delete
from app.middlewares.auth_middleware import login_required

stores_bp = Blueprint('stores', __name__)

@stores_bp.route('', methods=['GET'])
@login_required
def list_stores_route():
    return list_stores()

@stores_bp.route('/<store_id>', methods=['GET'])
@login_required
def get_store_route(store_id):
    return get_store(store_id)

@stores_bp.route('', methods=['POST'])
@login_required
def create_store_route():
    return create()

@stores_bp.route('/<store_id>', methods=['PUT'])
@login_required
def update_store_route(store_id):
    return update(store_id)

@stores_bp.route('/<store_id>', methods=['DELETE'])
@login_required
def delete_store_route(store_id):
    return delete(store_id)
