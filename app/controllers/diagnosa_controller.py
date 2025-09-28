# app/controllers/diagnosa_controller.py
from flask import request, session, redirect, url_for, render_template, flash
from app.controllers.forward_chaining_engine import ForwardChainingEngine
from app.config import get_connection
from app.models.hasil_diagnosa import HasilDiagnosa
import uuid

class DiagnosaController:
    def prosesGejala(self, request):
        # list checkbox name="gejala"[]
        selected = request.form.getlist("gejala")
        total      = len(selected)

        # Validasi jumlah gejala
        if total < 5 or total > 9:
            flash("Silakan pilih antara 5 – 9 gejala (dipilih: {} gejala)."
                  .format(total), "warning")
            return redirect(url_for("user.konsultasi"))
        
        if not selected:
            flash("Pilih minimal satu gejala.", "danger")
            return redirect(url_for("user.konsultasi"))

        engine = ForwardChainingEngine()
        penyakit_id = engine.inferensi(selected)

        if not penyakit_id:
            flash("Gejala tidak cocok dengan penyakit manapun.", "warning")
            return redirect(url_for("user.konsultasi"))

        # simpan hasil ke DB
        record_id = str(uuid.uuid4())[:8]
        user_id = session.get("user_id")
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO HasilDiagnosa_Tabel (id, userId, penyakitId, tanggal)
            VALUES (%s, %s, %s, NOW())
            """,
            (record_id, user_id, penyakit_id),
        )
        conn.commit()
        cur.close()
        conn.close()

        # redirect ke halaman hasil
        return redirect(url_for("user.tampilkan_hasil", hasil_id=record_id))

    def tampilkanHasil(self, hasil_id):
        conn = get_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute(
            """
            SELECT hd.*, p.namaPenyakit
            FROM HasilDiagnosa_Tabel hd
            JOIN Penyakit_Tabel p ON p.idPenyakit = hd.penyakitId
            WHERE hd.id = %s
            """,
            (hasil_id,),
        )
        data = cur.fetchone()
        cur.close()
        conn.close()

        if not data:
            flash("Hasil diagnosa tidak ditemukan.", "danger")
            return redirect(url_for("user.dashboard_user"))

        hasil = HasilDiagnosa(
            data["id"], data["userId"], data["penyakitId"], data["tanggal"]
        )
        return render_template(
            "user/hasil.html", hasil=hasil, nama_penyakit=data["namaPenyakit"], tanggal=data["tanggal"]
        )
