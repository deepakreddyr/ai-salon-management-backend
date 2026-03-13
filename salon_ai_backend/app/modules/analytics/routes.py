from flask import Blueprint
from .controller import dashboard, revenue, services, staff, customers
from app.middlewares.auth_middleware import login_required

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/dashboard', methods=['GET'])
@login_required
def dashboard_route():
    return dashboard()

@analytics_bp.route('/revenue', methods=['GET'])
@login_required
def revenue_route():
    return revenue()

@analytics_bp.route('/services', methods=['GET'])
@login_required
def services_route():
    return services()

@analytics_bp.route('/staff', methods=['GET'])
@login_required
def staff_route():
    return staff()

@analytics_bp.route('/customers', methods=['GET'])
@login_required
def customers_route():
    return customers()
