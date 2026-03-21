from flask import Flask, jsonify
from .config import Config
from .extensions import db, jwt, limiter, cors, migrate
from .utils.response import error_response

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    # db.init_app(app)  # Disabled to use Supabase REST SDK instead of SQLAlchemy
    jwt.init_app(app)
    limiter.init_app(app)
    cors.init_app(app)
    # migrate.init_app(app, db)

    from .extensions import init_supabase
    init_supabase(app)

    # Register blueprints (to be added as modules are created)
    from .modules.auth.routes import auth_bp
    from .modules.bookings.routes import bookings_bp
    from .modules.calls.routes import calls_bp
    from .modules.customers.routes import customers_bp
    from .modules.services.routes import services_bp
    from .modules.staff.routes import staff_bp, staff_services_bp, staff_availability_bp
    from .modules.stores.routes import stores_bp, store_services_bp
    from .modules.analytics.routes import analytics_bp
    from .modules.ai_insights.routes import ai_insights_bp
    from .modules.notifications.routes import notifications_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(bookings_bp, url_prefix='/api/bookings')
    app.register_blueprint(calls_bp, url_prefix='/api/calls')
    app.register_blueprint(customers_bp, url_prefix='/api/customers')
    app.register_blueprint(services_bp, url_prefix='/api/services')
    app.register_blueprint(staff_bp, url_prefix='/api/staff')
    app.register_blueprint(staff_services_bp, url_prefix='/api/staff-services')
    app.register_blueprint(staff_availability_bp, url_prefix='/api/staff-availability')
    app.register_blueprint(stores_bp, url_prefix='/api/stores')
    app.register_blueprint(store_services_bp, url_prefix='/api/store-services')
    app.register_blueprint(analytics_bp, url_prefix='/api/analytics')
    app.register_blueprint(ai_insights_bp, url_prefix='/api/ai-insights')
    app.register_blueprint(notifications_bp, url_prefix='/api/notifications')

    # Health check
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({"status": "healthy", "service": "AI Salon Receptionist Backend"}), 200

    # Global error handler
    @app.errorhandler(404)
    def not_found_error(error):
        return error_response("Resource not found", 404)

    @app.errorhandler(500)
    def internal_error(error):
        # db.session.rollback()
        return error_response("Internal server error", 500)

    return app
