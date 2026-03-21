from flask import Blueprint
from .controller import get_all, create_staff, assign_service, set_availability
from app.middlewares.auth_middleware import login_required

staff_bp = Blueprint('staff', __name__)

@staff_bp.route('', methods=['GET'])
@login_required
def get_staff_route():
    return get_all()

@staff_bp.route('', methods=['POST'])
@login_required
def create_staff_route():
    return create_staff()

# New Blueprints for specific paths if needed, but for now we can add them here 
# and register them with different prefixes in app/__init__.py if desired.
# OR we can just add them to a single blueprint and register it multiple times.
# BUT it's better to have separate blueprints for different /api/ resources.

staff_services_bp = Blueprint('staff_services', __name__)
@staff_services_bp.route('', methods=['POST'])
@login_required
def assign_service_route():
    return assign_service()

staff_availability_bp = Blueprint('staff_availability', __name__)
@staff_availability_bp.route('', methods=['GET'])
@login_required
def get_availability_route():
    from .controller import get_availability
    return get_availability()

@staff_availability_bp.route('', methods=['POST'])
@login_required
def set_availability_route():
    return set_availability()
