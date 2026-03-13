from flask import Blueprint
from .controller import list_staff, get_staff_member, create, update, delete
from app.middlewares.auth_middleware import login_required

staff_bp = Blueprint('staff', __name__)

@staff_bp.route('', methods=['GET'])
@login_required
def list_staff_route():
    return list_staff()

@staff_bp.route('/<staff_id>', methods=['GET'])
@login_required
def get_staff_route(staff_id):
    return get_staff_member(staff_id)

@staff_bp.route('', methods=['POST'])
@login_required
def create_staff_route():
    return create()

@staff_bp.route('/<staff_id>', methods=['PUT'])
@login_required
def update_staff_route(staff_id):
    return update(staff_id)

@staff_bp.route('/<staff_id>', methods=['DELETE'])
@login_required
def delete_staff_route(staff_id):
    return delete(staff_id)
