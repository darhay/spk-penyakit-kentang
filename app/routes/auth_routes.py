from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.config import get_connection
from werkzeug.security import generate_password_hash, check_password_hash
from app.controllers.auth_controller import AuthController
from app.controllers.registrasi_controller import RegistrasiController

auth = Blueprint('auth', __name__)


@auth.route("/", methods=["GET", "POST"])
def login():
    # Jika sudah login, langsung ke dashboard sesuai role
    if "user_id" in session:
        role = session.get("role")
        if role == "admin":
            return redirect(url_for("admin.dashboard_admin"))
        else:
            return redirect(url_for("user.dashboard_user"))
    if request.method == "POST":
        return AuthController().login(request)
    return render_template("auth/login.html")

@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        return RegistrasiController().simpanUserBaru(request)
    return render_template("auth/register.html")

@auth.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    return AuthController().forgot_username(request)

@auth.route("/verify-dob", methods=["GET", "POST"])
def verify_dob():
    return AuthController().verify_dob(request)

@auth.route("/reset-password", methods=["GET", "POST"])
def reset_password():
    return AuthController().reset_password(request)

@auth.route("/logout")
def logout():
    return AuthController().logout()
