from flask import request
from app.utils.response import success_response, error_response
from .service import get_stores, get_store_by_id, create_store, update_store, delete_store

def list_stores():
    filters = request.args.to_dict()
    stores = get_stores(filters)
    return success_response(data=stores)

def get_store(store_id):
    store = get_store_by_id(store_id)
    if store:
        return success_response(data=store)
    return error_response("Store not found", 404)

def create():
    data = request.get_json()
    store = create_store(data)
    return success_response(data=store, status_code=201)

def update(store_id):
    data = request.get_json()
    store = update_store(store_id, data)
    return success_response(data=store)

def delete(store_id):
    delete_store(store_id)
    return success_response(message="Store deleted successfully")
