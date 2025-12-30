"""Flask application."""
import os
from flask import Flask, render_template
from config import config
from src.routes.main_routes import main_bp
from src.routes.api_routes import api_bp
from src.services.file_service import FileService


def create_app(config_name=None):
    """Create and configure Flask application."""
    if config_name is None:
        config_name = os.environ.get("FLASK_ENV", "development")

    app = Flask(__name__)
    app.config.from_object(config[config_name])
    config[config_name].init_app(app)

    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp)

    # Error handlers
    @app.errorhandler(404)
    def not_found(e):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        app.logger.error(f"Server error: {str(e)}")
        return render_template("500.html"), 500

    # Cleanup old files on startup
    with app.app_context():
        file_service = FileService(app.config["UPLOAD_FOLDER"])
        deleted = file_service.cleanup_old_files(app.config["MAX_FILE_AGE_HOURS"])
        if deleted > 0:
            app.logger.info(f"Cleaned up {deleted} old files")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
