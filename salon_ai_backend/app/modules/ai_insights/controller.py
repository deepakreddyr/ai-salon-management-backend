from app.utils.response import success_response
from .service import get_frequent_questions, get_trends, get_sentiment_analysis

def questions():
    data = get_frequent_questions()
    return success_response(data=data)

def trends():
    data = get_trends()
    return success_response(data=data)

def sentiment():
    data = get_sentiment_analysis()
    return success_response(data=data)
