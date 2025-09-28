from flask import Blueprint
from flask import Blueprint, render_template, session, redirect, url_for
from app.controllers.hasil_diagnosa_controller import HasilDiagnosaController
from app.controllers.basis_pengetahuan_controller import BasisPengetahuanController
from app.controllers.gejala_controller import GejalaController
from app.controllers.penyakit_controller import PenyakitController
from app.controllers.aturan_controller import AturanController

admin = Blueprint('admin', __name__)

@admin.route("/admin/dashboard")
def dashboard_admin():
    if session.get("role") != "admin":
        return redirect(url_for("auth.login"))
    
    return render_template("admin/dashboard.html", nama=session.get("username"))

@admin.route("/admin/riwayat-diagnosa")
def riwayat_diagnosa():
    return HasilDiagnosaController().lihatRiwayatDiagnosa()

@admin.route("/admin/hasil/<hasil_id>")
def detail_hasil(hasil_id):
    return HasilDiagnosaController().detail_admin(hasil_id)

@admin.route("/admin/basis-pengetahuan")
def basis_pengetahuan():
    return BasisPengetahuanController().tampilkan()

@admin.route("/admin/basis-pengetahuan/gejala")
def basis_gejala():
    return BasisPengetahuanController().lihat_gejala()

@admin.route("/admin/basis-pengetahuan/penyakit")
def basis_penyakit():
    return BasisPengetahuanController().lihat_penyakit()

@admin.route("/admin/basis-pengetahuan/aturan")
def basis_aturan():
    return BasisPengetahuanController().lihat_aturan()

@admin.route("/admin/gejala")
def list_gejala():
    return GejalaController().list_gejala()

@admin.route("/admin/gejala/tambah", methods=["GET", "POST"])
def tambah_gejala():
    return GejalaController().tambahGejala()

@admin.route("/admin/gejala/edit/<idGejala>", methods=["GET", "POST"])
def edit_gejala(idGejala):
    return GejalaController().editGejala(idGejala)

@admin.route("/admin/gejala/hapus/<idGejala>")
def hapus_gejala(idGejala):
    return GejalaController().hapusGejala(idGejala)

@admin.route("/admin/penyakit")
def list_penyakit():
    return PenyakitController().listPenyakit()

@admin.route("/admin/penyakit/tambah", methods=["GET", "POST"])
def tambah_penyakit():
    return PenyakitController().tambahPenyakit()

@admin.route("/admin/penyakit/edit/<idPenyakit>", methods=["GET", "POST"])
def edit_penyakit(idPenyakit):
    return PenyakitController().editPenyakit(idPenyakit)

@admin.route("/admin/penyakit/hapus/<idPenyakit>")
def hapus_penyakit(idPenyakit):
    return PenyakitController().hapusPenyakit(idPenyakit)

@admin.route("/admin/aturan")
def lihatAturan():
    return AturanController().lihatAturan()

@admin.route("/admin/aturan/tambah", methods=["GET", "POST"])
def buat_aturan():
    return AturanController().buatAturan()

@admin.route("/admin/aturan/edit/<idPenyakit>", methods=["GET", "POST"])
def edit_aturan(idPenyakit):
    return AturanController().editAturan(idPenyakit)

@admin.route("/admin/aturan/hapus/<idPenyakit>")
def hapus_aturan(idPenyakit):
    return AturanController().hapusAturan(idPenyakit)
