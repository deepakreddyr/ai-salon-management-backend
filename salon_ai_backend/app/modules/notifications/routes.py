from flask import Blueprint
from .controller import list_notifications, send, update
from app.middlewares.auth_middleware import login_required

notifications_bp = Blueprint('notifications', __name__)

@notifications_bp.route('', methods=['GET'])
@login_required
def list_notifications_route():
    return list_notifications()

@notifications_bp.route('/send', methods=['POST'])
@login_required
def send_notification_route():
    return send()

@notifications_bp.route('/<id>', methods=['PUT'])
@login_required
def update_notification_route(id):
    return update(id)
