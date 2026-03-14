from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_cors import CORS
from flask_migrate import Migrate
from supabase import create_client, Client
import os

db = SQLAlchemy()
jwt = JWTManager()
limiter = Limiter(key_func=get_remote_address)
cors = CORS()
migrate = Migrate()

# Initialize Supabase Client (to be used by services)
supabase: Client = None

def init_supabase(app):
    global supabase
    url = app.config.get('SUPABASE_URL')
    key = app.config.get('SUPABASE_SERVICE_ROLE_KEY') or app.config.get('SUPABASE_KEY')
    if url and key:
        supabase = create_client(url, key)
