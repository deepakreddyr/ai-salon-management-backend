from flask import jsonify

def success_response(data=None, message="Operation successful", status_code=200):
    response = {
        "success": True,
        "message": message,
        "data": data if data is not None else {}
    }
    return jsonify(response), status_code

def error_response(message="Invalid request", status_code=400):
    response = {
        "success": False,
        "error": message
    }
    return jsonify(response), status_code
