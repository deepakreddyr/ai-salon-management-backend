from app.extensions import db
from .models import AnalyticsDaily
from datetime import datetime

def get_dashboard_summary(organization_id):
    """
    Fetch summary metrics for the dashboard.
    """
    # TODO: In a real implementation, this would aggregate data from AnalyticsDaily and other models
    # For now, returning a mock response that matches the expected frontend structure
    return {
        "kpis": [
            { "label": "Total Bookings Today", "value": "52", "change": "+15%", "up": True, "icon": "Calendar", "color": "text-primary" },
            { "label": "Revenue Today", "value": "$4,210", "change": "+10.5%", "up": True, "icon": "DollarSign", "color": "text-kpi-green" },
            { "label": "AI Calls Handled", "value": "78", "change": "+25%", "up": True, "icon": "Phone", "color": "text-kpi-blue" },
            { "label": "Missed Calls Recovered", "value": "22", "change": "+8", "up": True, "icon": "PhoneMissed", "color": "text-accent" },
        ],
        "kpis2": [
            { "label": "AI Booking Conversion", "value": "81%", "change": "+4.2%", "up": True, "icon": "Percent" },
            { "label": "Avg Ticket Size", "value": "$85", "change": "+$7", "up": True, "icon": "DollarSign" },
            { "label": "No-Show Rate", "value": "3.8%", "change": "-1.5%", "up": False, "icon": "TrendingDown" },
            { "label": "Returning Customers", "value": "68%", "change": "+3.2%", "up": True, "icon": "Users" },
        ]
    }
