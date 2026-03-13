from flask import Blueprint
from .controller import questions, trends, sentiment
from app.middlewares.auth_middleware import login_required

ai_insights_bp = Blueprint('ai_insights', __name__)

@ai_insights_bp.route('/questions', methods=['GET'])
@login_required
def questions_route():
    return questions()

@ai_insights_bp.route('/trends', methods=['GET'])
@login_required
def trends_route():
    return trends()

@ai_insights_bp.route('/sentiment', methods=['GET'])
@login_required
def sentiment_route():
    return sentiment()
