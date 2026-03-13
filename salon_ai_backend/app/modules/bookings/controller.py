from flask import request
from app.utils.response import success_response, error_response
from .service import get_bookings, get_booking_by_id, create_booking, update_booking, delete_booking

def list_bookings():
    filters = request.args.to_dict()
    bookings = get_bookings(filters)
    return success_response(data=bookings)

def get_booking(booking_id):
    booking = get_booking_by_id(booking_id)
    if booking:
        return success_response(data=booking)
    return error_response("Booking not found", 404)

def create():
    data = request.get_json()
    booking = create_booking(data)
    return success_response(data=booking, status_code=201)

def update(booking_id):
    data = request.get_json()
    booking = update_booking(booking_id, data)
    return success_response(data=booking)

def delete(booking_id):
    delete_booking(booking_id)
    return success_response(message="Booking deleted successfully")
