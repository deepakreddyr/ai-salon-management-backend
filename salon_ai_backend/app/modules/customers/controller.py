from flask import request
from app.utils.response import success_response, error_response
from .service import get_customers, get_customer_by_id, create_customer, update_customer, delete_customer

def list_customers():
    filters = request.args.to_dict()
    customers = get_customers(filters)
    return success_response(data=customers)

def get_customer(customer_id):
    customer = get_customer_by_id(customer_id)
    if customer:
        return success_response(data=customer)
    return error_response("Customer not found", 404)

def create():
    data = request.get_json()
    customer = create_customer(data)
    return success_response(data=customer, status_code=201)

def update(customer_id):
    data = request.get_json()
    customer = update_customer(customer_id, data)
    return success_response(data=customer)

def delete(customer_id):
    delete_customer(customer_id)
    return success_response(message="Customer deleted successfully")
