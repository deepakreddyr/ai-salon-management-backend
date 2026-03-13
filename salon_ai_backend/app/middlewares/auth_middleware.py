from flask_jwt_extended import jwt_required, get_jwt_identity
from functools import wraps
from app.utils.response import error_response

def login_required(f):
    @wraps(f)
    @jwt_required()
    def decorated_function(*args, **kwargs):
        # TODO: Add additional user validation logic if needed
        return f(*args, **kwargs)
    return decorated_function
