from flask import Blueprint
from .controller import get_all, create
from app.middlewares.auth_middleware import login_required

bookings_bp = Blueprint('bookings', __name__)

@bookings_bp.route('', methods=['GET'])
@login_required
def get_bookings_route():
    return get_all()

@bookings_bp.route('', methods=['POST'])
@login_required
def create_booking_route():
    return create()
