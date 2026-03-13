from flask import Blueprint
from .controller import list_bookings, get_booking, create, update, delete
from app.middlewares.auth_middleware import login_required

bookings_bp = Blueprint('bookings', __name__)

@bookings_bp.route('', methods=['GET'])
@login_required
def list_bookings_route():
    return list_bookings()

@bookings_bp.route('/<booking_id>', methods=['GET'])
@login_required
def get_booking_route(booking_id):
    return get_booking(booking_id)

@bookings_bp.route('', methods=['POST'])
@login_required
def create_booking_route():
    return create()

@bookings_bp.route('/<booking_id>', methods=['PUT'])
@login_required
def update_booking_route(booking_id):
    return update(booking_id)

@bookings_bp.route('/<booking_id>', methods=['DELETE'])
@login_required
def delete_booking_route(booking_id):
    return delete(booking_id)
