from flask import Blueprint
from .controller import get_all, create, lookup
from app.middlewares.auth_middleware import login_required

customers_bp = Blueprint('customers', __name__)

@customers_bp.route('', methods=['GET'])
@login_required
def get_customers_route():
    return get_all()

@customers_bp.route('/lookup', methods=['GET'])
@login_required
def lookup_customer_route():
    return lookup()

@customers_bp.route('', methods=['POST'])
@login_required
def create_customer_route():
    return create()
