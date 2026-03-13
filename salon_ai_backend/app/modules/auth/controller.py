from flask import request
from app.utils.response import success_response, error_response
from .service import register_user, login_user, get_user_by_id

def register():
    data = request.get_json()
    # TODO: validate data
    result = register_user(data)
    return success_response(data=result, message="User registered successfully", status_code=201)

def login():
    data = request.get_json()
    # TODO: validate data
    result = login_user(data)
    if result:
        return success_response(data=result, message="Login successful")
    return error_response("Invalid credentials", 401)

def logout():
    # TODO: implement logout logic
    return success_response(message="Logged out successfully")

def get_me():
    # TODO: get current user id from JWT
    user_id = "current-user-id" 
    user = get_user_by_id(user_id)
    return success_response(data=user)
