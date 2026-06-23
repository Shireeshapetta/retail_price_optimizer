from flask import Flask
from routes.auth_routes import auth_bp
from routes.predict_routes import predict_bp

from routes.llm_routes import llm_bp
from routes.history_routes import history_bp
from routes.analytics_routes import analytics_bp
app = Flask(__name__)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(predict_bp, url_prefix="/predict")

app.register_blueprint(llm_bp, url_prefix="/ai")
app.register_blueprint(history_bp, url_prefix="/history")

app.register_blueprint(analytics_bp, url_prefix="/analytics")
if __name__ == "__main__":
    app.run(debug=True)