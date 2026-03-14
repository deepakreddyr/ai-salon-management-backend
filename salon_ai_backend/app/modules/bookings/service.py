from app.extensions import supabase
from datetime import datetime

def get_bookings(organization_id):
    """
    Fetch bookings for the organization from Supabase.
    """
    if not organization_id:
        return []
        
    try:
        # Fetch bookings with inner joins to get names
        # Supabase Python SDK handles foreign keys using the select string syntax
        response = supabase.table('bookings').select(
            "id, booking_time, status, "
            "customers(name), "
            "services(name, duration_minutes), "
            "staff(name), "
            "stores(name)"
        ).eq('organization_id', organization_id).execute()
        
        bookings = response.data
        result = []
        
        day_mapping = {0: 1, 1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 7}
        
        for b in bookings:
            booking_time_str = b.get('booking_time')
            try:
                # Handle ISO 8601 strings returned by Supabase
                booking_time = datetime.fromisoformat(booking_time_str.replace('Z', '+00:00'))
            except Exception:
                booking_time = datetime.utcnow()
                
            customer_data = b.get('customers') or {}
            service_data = b.get('services') or {}
            staff_data = b.get('staff') or {}
            store_data = b.get('stores') or {}
            
            duration_minutes = service_data.get('duration_minutes') or 60
            
            result.append({
                "id": b.get('id'),
                "customer": customer_data.get('name', 'Unknown'),
                "service": service_data.get('name', 'Unknown Service'),
                "staff": staff_data.get('name', 'Unassigned'),
                "time": booking_time.strftime("%I:%M %p").lstrip('0'),
                "day": day_mapping.get(booking_time.weekday(), 1),
                "date": booking_time.strftime("%Y-%m-%d"),
                "duration": max(1, duration_minutes // 60),
                "store": store_data.get('name', 'Main Store'),
                "status": b.get('status', 'confirmed')
            })
            
        return result
    except Exception as e:
        print(f"Error fetching bookings from Supabase: {e}")
        return []

def get_or_create(table_name, match_dict, insert_dict):
    """Helper to get or create a record using Supabase"""
    query = supabase.table(table_name).select('id')
    for k, v in match_dict.items():
        query = query.eq(k, v)
        
    response = query.execute()
    if response.data and len(response.data) > 0:
        return response.data[0]['id']
        
    insert_response = supabase.table(table_name).insert(insert_dict).execute()
    if insert_response.data and len(insert_response.data) > 0:
        return insert_response.data[0]['id']
    return None

def create_booking(organization_id, data):
    """
    Create a new booking and auto-create related entities if they don't exist in Supabase.
    """
    if not organization_id:
        raise ValueError("organization_id is required")

    customer_name = data.get('customerName', 'New Customer')
    service_name = data.get('serviceName', 'General Service')
    staff_name = data.get('staffName', 'Unassigned Staff')
    store_name = data.get('storeName', 'Main Store')
    
    # Get or create Store
    store_id = get_or_create(
        'stores', 
        {'organization_id': organization_id, 'name': store_name},
        {'organization_id': organization_id, 'name': store_name}
    )
        
    # Get or create Staff
    staff_id = get_or_create(
        'staff',
        {'store_id': store_id, 'name': staff_name},
        {'store_id': store_id, 'name': staff_name}
    ) if store_id else None
        
    # Get or create Service
    service_id = get_or_create(
        'services',
        {'organization_id': organization_id, 'name': service_name},
        {'organization_id': organization_id, 'name': service_name, 'duration_minutes': 60, 'price': 50.0}
    )
        
    # Get or create Customer
    customer_id = get_or_create(
        'customers',
        {'organization_id': organization_id, 'name': customer_name},
        {'organization_id': organization_id, 'name': customer_name, 'phone': '555-0000'}
    )

    booking_date_str = data.get('date', datetime.utcnow().strftime('%Y-%m-%d'))
    booking_time_str = data.get('time', '09:00 AM')
    
    dt_str = f"{booking_date_str} {booking_time_str}"
    try:
        booking_time = datetime.strptime(dt_str, "%Y-%m-%d %I:%M %p")
    except ValueError:
        try:
            booking_time = datetime.strptime(f"{booking_date_str} {booking_time_str}", "%Y-%m-%d %H:%M")
        except ValueError:
            booking_time = datetime.utcnow()
            
    # Insert Booking
    booking_data = {
        'organization_id': organization_id,
        'store_id': store_id,
        'customer_id': customer_id,
        'staff_id': staff_id,
        'service_id': service_id,
        'booking_time': booking_time.isoformat(),
        'status': 'confirmed'
    }
    
    response = supabase.table('bookings').insert(booking_data).execute()
    
    if not response.data:
        raise Exception("Failed to create booking in Supabase")
        
    return {"message": "Booking created successfully", "id": response.data[0]['id']}

