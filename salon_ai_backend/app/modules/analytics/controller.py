from app.utils.response import success_response
from .service import (
    get_dashboard_data, get_revenue_analytics, get_service_analytics,
    get_staff_analytics, get_customer_analytics
)

def dashboard():
    data = get_dashboard_data()
    return success_response(data=data)

def revenue():
    data = get_revenue_analytics()
    return success_response(data=data)

def services():
    data = get_service_analytics()
    return success_response(data=data)

def staff():
    data = get_staff_analytics()
    return success_response(data=data)

def customers():
    data = get_customer_analytics()
    return success_response(data=data)
