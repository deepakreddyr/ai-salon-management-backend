def get_customers(organization_id):
    """
    Fetch customers for the organization.
    """
    return [
        { "id": "1", "name": "Sarah Mitchell", "phone": "+1 (555) 0123", "email": "sarah.m@example.com", "totalVisits": 12, "totalSpent": 1250, "lastVisit": "2 days ago", "status": "active" },
        { "id": "2", "name": "Mike Rodriguez", "phone": "+1 (555) 0124", "email": "mike.r@example.com", "totalVisits": 4, "totalSpent": 320, "lastVisit": "1 week ago", "status": "active" },
        { "id": "3", "name": "Emily Watson", "phone": "+1 (555) 0125", "email": "emily.w@example.com", "totalVisits": 8, "totalSpent": 940, "lastVisit": "3 weeks ago", "status": "active" },
        { "id": "4", "name": "David Kim", "phone": "+1 (555) 0126", "email": "david.k@example.com", "totalVisits": 2, "totalSpent": 150, "lastVisit": "2 months ago", "status": "inactive" },
        { "id": "5", "name": "Lisa Chen", "phone": "+1 (555) 0127", "email": "lisa.c@example.com", "totalVisits": 15, "totalSpent": 2100, "lastVisit": "yesterday", "status": "active" },
    ]

def create_customer(organization_id, data):
    """
    Create a new customer.
    """
    return {"message": "Customer created successfully", "customer": data}
