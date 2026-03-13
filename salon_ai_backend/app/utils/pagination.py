from flask import request

def paginate(query):
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # TODO: implement SQLAlchemy pagination logic
    # pagination = query.paginate(page=page, per_page=per_page)
    # return pagination
    return query
