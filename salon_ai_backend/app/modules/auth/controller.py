from flask import request
from app.utils.response import success_response, error_response
from .service import register_user, login_user, sign_out
import logging

logger = logging.getLogger(__name__)

def register():
    data = request.get_json()
    if not data or not data.get('email') or not data.get('password'):
        return error_response("Email and password are required", 400)
    
    if not data.get('organization_name'):
        return error_response("organization_name is required", 400)

    try:
        result = register_user(data)
        return success_response(
            data={"user": result.user.dict() if result.user else None},
            message="User registration initiated. Check your email if confirmation is enabled.", 
            status_code=201
        )
    except ValueError as e:
        return error_response(str(e), 400)
    except Exception as e:
        return error_response(str(e), 400)

def login():
    data = request.get_json()
    if not data or not data.get('email') or not data.get('password'):
        return error_response("Email and password are required", 400)
        
    try:
        result = login_user(data)
        user_id = result.user.id
        
        # Fetch organization_id from public.users table
        from app.extensions import supabase
        user_data = supabase.table("users").select("organization_id").eq("id", user_id).execute()
        
        organization_id = None
        if user_data.data:
            organization_id = user_data.data[0].get("organization_id")
            
        # Onboarding completeness checks
        stores = []
        services = []
        staff = []
        onboarding_completed = False
        store_id = None
        
        if organization_id:
            from app.modules.stores.service import get_stores
            from app.modules.services.service import get_services
            from app.modules.staff.service import get_staff
            
            stores = get_stores(organization_id)
            services = get_services(organization_id)
            staff = get_staff(organization_id)
            
            # Check if all steps are completed
            if stores and services and staff:
                onboarding_completed = True
            
            if stores:
                store_id = stores[0].get("id")
        
        # Return extended session data
        return success_response(
            data={
                "session": {
                    "access_token": result.session.access_token,
                    "refresh_token": result.session.refresh_token,
                    "expires_at": result.session.expires_at,
                    "user": {
                        **result.user.dict(),
                        "organization_id": organization_id,
                        "store_id": store_id,
                        "onboarding_completed": onboarding_completed
                    }
                }
            }, 
            message="Login successful"
        )
    except Exception as e:
        logger.error(f"Login failed: {str(e)}")
        return error_response(f"Invalid credentials or authentication error: {str(e)}", 401)

def logout():
    try:
        sign_out()
        return success_response(message="Logged out successfully")
    except Exception as e:
        return error_response(str(e), 400)

def get_me():
    # This will be called after passing through auth_middleware
    # which will attach user info to a global context or request g
    from flask import g
    user_payload = getattr(g, 'user', None)
    organization_id = getattr(g, 'organization_id', None)
    user_id = getattr(g, 'user_id', None)
    
    if not user_payload:
        return error_response("User not found", 404)
        
    # Onboarding completeness checks
    stores = []
    services = []
    staff = []
    onboarding_completed = False
    store_id = None
    
    if organization_id:
        from app.modules.stores.service import get_stores
        from app.modules.services.service import get_services
        from app.modules.staff.service import get_staff
        
        stores = get_stores(organization_id)
        services = get_services(organization_id)
        staff = get_staff(organization_id)
        
        # Check if all steps are completed
        if stores and services and staff:
            onboarding_completed = True
        
        if stores:
            store_id = stores[0].get("id")
            
    return success_response(data={
        "user": {
            **user_payload,
            "organization_id": organization_id,
            "store_id": store_id,
            "onboarding_completed": onboarding_completed
        }
    })

def refresh():
    data = request.get_json()
    refresh_token = data.get('refresh_token')
    if not refresh_token:
        return error_response("refresh_token is required", 400)
    
    try:
        from .service import refresh_session
        result = refresh_session(refresh_token)
        return success_response(
            data={
                "session": {
                    "access_token": result.session.access_token,
                    "refresh_token": result.session.refresh_token,
                    "expires_at": result.session.expires_at,
                    "user": result.user.dict() if result.user else None
                }
            },
            message="Token refreshed successfully"
        )
    except Exception as e:
        logger.error(f"Token refresh failed: {str(e)}")
        return error_response(f"Refresh failed: {str(e)}", 401)
