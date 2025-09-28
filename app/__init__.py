# app/__init__.py

from flask import Flask
from datetime import datetime

app = Flask(__name__)
app.secret_key = "ini_rahasia_dan_boleh_kamu_ganti"

@app.context_processor
def inject_now():
    return {'now': datetime.now}

# Import dan daftarkan semua blueprint yang dibutuhkan
from app.routes.auth_routes import auth
from app.routes.user_routes import user
from app.routes.admin_routes import admin

app.register_blueprint(auth)
app.register_blueprint(user)
app.register_blueprint(admin)
