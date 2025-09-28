from flask import Blueprint
from flask import Blueprint, render_template, session, redirect, url_for, request
from app.controllers.diagnosa_controller import DiagnosaController
from app.controllers.hasil_diagnosa_controller import HasilDiagnosaController
from app.config import get_connection

user = Blueprint('user', __name__)

@user.route("/user/dashboard")
def dashboard_user():
    if session.get("role") != "user":
        return redirect(url_for("auth.login"))

    return render_template("user/dashboard.html", nama=session.get("username"))

@user.route("/user/konsultasi", methods=["GET"])
def konsultasi():
    conn = get_connection()
    cur  = conn.cursor(dictionary=True)
    cur.execute("SELECT idGejala, namaGejala FROM Gejala_Tabel ORDER BY idGejala")
    gejala = cur.fetchall()
    cur.close(); conn.close()
    return render_template("user/konsultasi.html", gejala=gejala)

@user.route("/user/konsultasi", methods=["POST"])
def proses_konsultasi():
    return DiagnosaController().prosesGejala(request)

@user.route("/user/hasil/<hasil_id>")
def tampilkan_hasil(hasil_id):
    return DiagnosaController().tampilkanHasil(hasil_id)

@user.route("/user/hasil-terakhir")
def hasil_terakhir():
    return HasilDiagnosaController().hasil_terakhir_user()
