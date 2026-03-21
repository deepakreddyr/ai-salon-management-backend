from flask import Blueprint
from .controller import register, login, logout, get_me
from app.middlewares.auth_middleware import login_required
from app.middlewares.rate_limit_middleware import sensitive_limit

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
@sensitive_limit
def register_route():
    return register()

@auth_bp.route('/login', methods=['POST'])
@sensitive_limit
def login_route():
    return login()

@auth_bp.route('/refresh', methods=['POST'])
def refresh_route():
    from .controller import refresh
    return refresh()

@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout_route():
    return logout()

@auth_bp.route('/me', methods=['GET'])
@login_required
def get_me_route():
    return get_me()
