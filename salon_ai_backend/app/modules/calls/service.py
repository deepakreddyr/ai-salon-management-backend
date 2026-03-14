def get_calls(organization_id):
    """
    Fetch recent AI call logs.
    """
    return [
        { "id": "1", "phone": "+1 (555) 0142", "type": "inbound", "duration": "2m 14s", "status": "booked", "time": "10:24 AM", "intent": "New Booking" },
        { "id": "2", "phone": "+1 (555) 0184", "type": "inbound", "duration": "4m 02s", "status": "transferred", "time": "9:15 AM", "intent": "Complex Inquiry" },
        { "id": "3", "phone": "+1 (555) 0199", "type": "outbound", "duration": "1m 45s", "status": "confirmed", "time": "Yesterday", "intent": "Appointment Reminder" },
        { "id": "4", "phone": "+1 (555) 0211", "type": "inbound", "duration": "0m 45s", "status": "resolved", "time": "Yesterday", "intent": "Opening Hours" },
        { "id": "5", "phone": "+1 (555) 0244", "type": "outbound", "duration": "1m 12s", "status": "voicemail", "time": "Yesterday", "intent": "Waitlist Opening" },
    ]
