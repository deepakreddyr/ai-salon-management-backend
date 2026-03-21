from flask import current_app
from app.extensions import supabase
import logging

logger = logging.getLogger(__name__)

# service.py
def register_user(data):
    email = data.get('email')
    password = data.get('password')
    name = data.get('name')
    organization_name = data.get('organization_name')

    if not organization_name:
        raise ValueError("organization_name is required")

    try:
        # Uses admin API — no confirmation email sent
        response = supabase.auth.admin.create_user({
            "email": email,
            "password": password,
            "email_confirm": True  # auto-confirms the user
        })

        if not response.user:
            raise Exception("User creation failed")

        user_id = response.user.id

        # Create organization
        org = supabase.table("organizations").insert({
            "name": organization_name,
            "owner_email": email,
            "subscription_plan": "starter"
        }).execute()

        org_id = org.data[0]["id"]

        # Link user to org
        supabase.table("users").update({
            "organization_id": org_id,
            "name": name,
            "role": "admin"
        }).eq("id", user_id).execute()

        return response

    except Exception as e:
        logger.error(f"Registration Error: {str(e)}")
        raise e

def login_user(data):
    """
    Proxy login to Supabase Auth.
    """
    email = data.get('email')
    password = data.get('password')
    
    try:
        response = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })
        return response
    except Exception as e:
        logger.error(f"Supabase Login Error: {str(e)}")
        raise e

def sign_out():
    """
    Sign out user from Supabase.
    """
    try:
        supabase.auth.sign_out()
    except Exception as e:
        logger.error(f"Supabase SignOut Error: {str(e)}")
        raise e

def get_user_by_id(user_id):
    # This might involve querying the public.users table or using supabase.auth.admin
    # For proxy auth, we mostly rely on the JWT context
    pass

def refresh_session(refresh_token):
    """
    Refresh Supabase session using refresh_token.
    """
    try:
        response = supabase.auth.refresh_session(refresh_token)
        return response
    except Exception as e:
        logger.error(f"Supabase Refresh Error: {str(e)}")
        raise e
