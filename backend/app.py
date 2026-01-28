from flask import Flask, jsonify
from flask_jwt_extended import JWTManager
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_cors import CORS
from dotenv import load_dotenv
import os
import logging

load_dotenv()

def create_app():
    app = Flask(__name__)
    
    # Configurations
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET")
    app.config["MONGO_URI"] = os.getenv("MONGO_URI")
    
    # Initialize Extensions
    CORS(app)
    jwt = JWTManager(app)
    limiter = Limiter(
        get_remote_address,
        app=app,
        default_limits=["200 per day", "50 per hour"],
        storage_uri="memory://"
    )
    
    # Register Blueprints
    from routes.auth import auth_bp
    from routes.video import video_bp
    
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(video_bp, url_prefix="/")
    
    # Setup Logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    logger.info("Application started")
    
    @app.route("/health")
    def health_check():
        return jsonify({"status": "healthy"}), 200

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
