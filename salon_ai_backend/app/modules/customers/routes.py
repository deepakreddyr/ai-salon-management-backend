from flask import Blueprint
from .controller import list_customers, get_customer, create, update, delete
from app.middlewares.auth_middleware import login_required

customers_bp = Blueprint('customers', __name__)

@customers_bp.route('', methods=['GET'])
@login_required
def list_customers_route():
    return list_customers()

@customers_bp.route('/<customer_id>', methods=['GET'])
@login_required
def get_customer_route(customer_id):
    return get_customer(customer_id)

@customers_bp.route('', methods=['POST'])
@login_required
def create_customer_route():
    return create()

@customers_bp.route('/<customer_id>', methods=['PUT'])
@login_required
def update_customer_route(customer_id):
    return update(customer_id)

@customers_bp.route('/<customer_id>', methods=['DELETE'])
@login_required
def delete_customer_route(customer_id):
    return delete(customer_id)
