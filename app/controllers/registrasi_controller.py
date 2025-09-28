from flask import flash, session, redirect, url_for, render_template
from app.config import get_connection
from werkzeug.security import generate_password_hash

class RegistrasiController:
    def validasiUsername(self, username):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM User_Tabel WHERE username = %s", (username,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        return user is None  # True kalau username belum terpakai

    def simpanUserBaru(self, request):
        username = request.form["username"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]
        nama_lengkap = request.form["nama_lengkap"]
        tanggal_lahir = request.form["tanggal_lahir"]
        user_id = f"U{username[:2].upper()}01"  # contoh format ID

        if password != confirm_password:
            flash("Password dan konfirmasi tidak cocok!", "danger")
            return render_template("auth/register.html")

        if not self.validasiUsername(username):
            flash("Username sudah digunakan!", "danger")
            return render_template("auth/register.html")

        hashed_password = generate_password_hash(password)

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO User_Tabel (id, username, password, role, nama_lengkap, tanggal_lahir)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (user_id, username, hashed_password, "user", nama_lengkap, tanggal_lahir))
        conn.commit()
        cursor.close()
        conn.close()

        #flash("Registrasi berhasil! Silakan login.", "success")
        return redirect(url_for("auth.login"))
