from flask import g, request
from app.utils.response import success_response, error_response
from .service import get_calls, handle_ringg_webhook

def get_all():
    organization_id = getattr(g, 'organization_id', None)
    try:
        data = get_calls(organization_id)
        return success_response(data=data)
    except Exception as e:
        return error_response(str(e), 500)

def ringg_webhook():
    try:
        payload = request.get_json()
        print("payload",payload)
        if not payload:
            return error_response("Invalid payload", 400)
        result = handle_ringg_webhook(payload)
        return success_response(data=result, message="Webhook processed successfully")
    except Exception as e:
        print(f"Webhook error: {str(e)}")
        return error_response(str(e), 500)

def get_availability(to_number):
    try:
        from .service import get_booking_availability
        data = get_booking_availability(to_number)
        return success_response(data=data)
    except Exception as e:
        print(f"Availability API error: {str(e)}")
        return error_response(str(e), 500)
