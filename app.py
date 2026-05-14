from flask import Flask
from config import Config
from models.sale_model import db

from routes.sales_routes import sales_bp
from routes.dashboard_routes import dashboard_bp
from routes.ai_routes import ai_bp

# =========================
# AUTO OPEN BROWSER
# =========================

import webbrowser
from threading import Timer

# =========================
# CREATE FLASK APP
# =========================

app = Flask(__name__)

# =========================
# LOAD CONFIG
# =========================

app.config.from_object(Config)

# =========================
# INITIALIZE DATABASE
# =========================

db.init_app(app)

# =========================
# CREATE DATABASE TABLES
# =========================

with app.app_context():
    db.create_all()

# =========================
# REGISTER BLUEPRINTS
# =========================

app.register_blueprint(sales_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(ai_bp)

# =========================
# AUTO OPEN BROWSER FUNCTION
# =========================

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

# =========================
# RUN FLASK APP
# =========================

if __name__ == "__main__":

    # Open browser automatically
    Timer(1, open_browser).start()

    # Run Flask app
    app.run(debug=True)