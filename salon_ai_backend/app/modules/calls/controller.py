from flask import request
from app.utils.response import success_response, error_response
from .service import get_calls, get_call_by_id, create_call_log

def list_calls():
    filters = request.args.to_dict()
    calls = get_calls(filters)
    return success_response(data=calls)

def get_call(call_id):
    call = get_call_by_id(call_id)
    if call:
        return success_response(data=call)
    return error_response("Call log not found", 404)

def create():
    data = request.get_json()
    call = create_call_log(data)
    return success_response(data=call, status_code=201)
