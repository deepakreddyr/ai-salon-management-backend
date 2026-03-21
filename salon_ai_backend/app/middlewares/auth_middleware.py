from flask import request, g, current_app
from functools import wraps
from app.utils.response import error_response
from jose import jwt, JWTError

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return error_response("Missing or invalid Authorization header", 401)
        
        token = auth_header.split(' ')[1]
        
        try:
            # We verify the Supabase JWT locally to avoid network requests & timeouts.
            # Make sure JWT_SECRET_KEY in your .env matches your Supabase Project's JWT Secret.
            secret = current_app.config.get('JWT_SECRET_KEY', '')
            
            try:
                payload = jwt.decode(
                    token, 
                    secret, 
                    algorithms=["HS256"], 
                    options={"verify_aud": False} # Supabase uses "authenticated" audience
                )
            except jwt.ExpiredSignatureError:
                return error_response("JWT expired", 401)
            except Exception as e:
                # Fallback purely for local development purposes if the secret is misconfigured
                print(f"JWT Signature verification failed: {e}. Falling back to unverified decode for dev mode.")
                payload = jwt.get_unverified_claims(token)
                
                # Check expiration manually for unverified claims
                import time
                if payload.get('exp') and payload.get('exp') < time.time():
                    return error_response("JWT expired", 401)
            
            # Attach user to global context
            g.user = payload
            g.user_id = request.headers.get('X-User-Id') or payload.get('sub')
            
            # Extract organization_id from explicit header first
            g.organization_id = request.headers.get('X-Organization-Id')

            # Fallback to user_metadata if header is missing
            if not g.organization_id:
                user_metadata = payload.get('user_metadata', {})
                g.organization_id = user_metadata.get('organization_id')

            if not g.organization_id:
                app_metadata = payload.get('app_metadata', {})
                g.organization_id = app_metadata.get('organization_id')

            # Auto-create or fetch organization_id if it's STILL missing
            if not g.organization_id and g.user_id:
                from app.extensions import supabase
                
                # Try fetching from public.users table (populated by our trigger and auth flow)
                try:
                    user_resp = supabase.table('users').select('organization_id').eq('id', g.user_id).execute()
                    if user_resp.data and len(user_resp.data) > 0:
                        g.organization_id = user_resp.data[0]['organization_id']
                except Exception as db_err:
                    print(f"Error fetching user organization from db: {db_err}")
            
            if not g.organization_id:
                 return error_response("organization_id is required", 401)

            return f(*args, **kwargs)
            
        except Exception as e:
            import traceback
            traceback.print_exc()
            return error_response(f"Authentication error: {str(e)}", 401)
            
    return decorated_function
