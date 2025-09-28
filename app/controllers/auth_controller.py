from flask import session, redirect, url_for, flash, render_template
from app.config import get_connection
from app.models.user import User
from app.models.admin import Admin
from werkzeug.security import check_password_hash
from werkzeug.security import generate_password_hash

class AuthController:
    def login(self, request):
        username = request.form["username"]
        password_input = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM User_Tabel WHERE username = %s", (username,))
        user_data = cursor.fetchone()

        cursor.close()
        conn.close()

        if user_data:
            stored_password = user_data["password"]
            role = user_data["role"]

            if role == "admin" and stored_password == password_input:
                admin = Admin(user_data["id"], username, stored_password)
                session["user_id"] = admin.id_admin
                session["username"] = admin.username
                session["role"] = role
                return redirect(url_for("admin.dashboard_admin"))

            elif role == "user" and check_password_hash(stored_password, password_input):
                user = User(user_data["id"], username, stored_password, user_data["nama_lengkap"], user_data["tanggal_lahir"])
                session["user_id"] = user.id_user
                session["username"] = user.username
                session["role"] = role
                return redirect(url_for("user.dashboard_user"))

        flash("Username atau password salah!", "danger")
        return render_template("auth/login.html")


    def logout(self):
        session.clear()
        flash("Berhasil logout.", "success")
        return redirect(url_for("auth.login"))
    

    def forgot_username(self, request):
        if request.method == "POST":
            username = request.form["username"]

            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM User_Tabel WHERE username = %s", (username,))
            user = cursor.fetchone()
            cursor.close()
            conn.close()

            if user:
                session["reset_username"] = username
                return redirect(url_for("auth.verify_dob"))
            else:
                flash("Username tidak ditemukan!", "danger")

        return render_template("auth/forgot_password.html")


    def verify_dob(self, request):
        if "reset_username" not in session:
            return redirect(url_for("auth.forgot_password"))

        if request.method == "POST":
            tanggal_lahir = request.form["tanggal_lahir"]
            username = session["reset_username"]

            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM User_Tabel WHERE username = %s AND tanggal_lahir = %s",
                           (username, tanggal_lahir))
            user = cursor.fetchone()
            cursor.close()
            conn.close()

            if user:
                session["verifikasi_lolos"] = True
                return redirect(url_for("auth.reset_password"))
            else:
                flash("Verifikasi gagal!", "danger")

        return render_template("auth/verify_dob.html")
    

    def reset_password(self, request):
        if "reset_username" not in session or "verifikasi_lolos" not in session:
            return redirect(url_for("auth.forgot_password"))

        if request.method == "POST":
            new_password = request.form["new_password"]
            confirm_password = request.form["confirm_password"]

            if new_password != confirm_password:
                flash("Password tidak cocok!", "danger")
                return render_template("auth/reset_password.html")

            hashed_pw = generate_password_hash(new_password)
            username = session["reset_username"]

            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("UPDATE User_Tabel SET password = %s WHERE username = %s",
                           (hashed_pw, username))
            conn.commit()
            cursor.close()
            conn.close()

            session.pop("reset_username", None)
            session.pop("verifikasi_lolos", None)
            return redirect(url_for("auth.login"))

        return render_template("auth/reset_password.html")
    
    