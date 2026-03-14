def get_notifications(organization_id):
    """
    Fetch notifications.
    """
    return [
        { "id": "1", "title": "New Booking", "message": "Sarah M. booked a Haircut for tomorrow at 2 PM.", "time": "2 minutes ago", "read": False, "type": "booking" },
        { "id": "2", "title": "Missed Call Handled", "message": "The AI handled a missed call from +1 555-0142 and successfully booked an appointment.", "time": "1 hour ago", "read": False, "type": "call" },
        { "id": "3", "title": "Staff Schedule Alert", "message": "Maya C. has requested time off for next Friday.", "time": "3 hours ago", "read": True, "type": "system" },
    ]
