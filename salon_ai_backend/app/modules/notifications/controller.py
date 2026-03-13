from flask import request
from app.utils.response import success_response
from .service import get_notifications, send_notification, update_notification_status

def list_notifications():
    notifications = get_notifications()
    return success_response(data=notifications)

def send():
    data = request.get_json()
    result = send_notification(data)
    return success_response(data=result, message="Notification sent successfully")

def update(id):
    data = request.get_json()
    result = update_notification_status(id, data)
    return success_response(data=result)
