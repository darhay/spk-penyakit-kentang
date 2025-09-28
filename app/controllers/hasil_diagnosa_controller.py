# app/controllers/hasil_diagnosa_controller.py
from flask import session, render_template, redirect, url_for, flash
from app.config import get_connection

class HasilDiagnosaController:

    def lihatRiwayatDiagnosa(self):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur  = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT hd.id, u.username, p.namaPenyakit, hd.tanggal
            FROM HasilDiagnosa_Tabel hd
            JOIN User_Tabel      u ON u.id = hd.userId
            JOIN Penyakit_Tabel  p ON p.idPenyakit = hd.penyakitId
            ORDER BY hd.tanggal DESC
        """)
        data = cur.fetchall()
        cur.close(); conn.close()

        return render_template("admin/riwayat.html", data=data)
    

    def detail_admin(self, hasil_id):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur  = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT hd.*, u.username, p.namaPenyakit
            FROM HasilDiagnosa_Tabel hd
            JOIN User_Tabel      u ON u.id = hd.userId
            JOIN Penyakit_Tabel  p ON p.idPenyakit = hd.penyakitId
            WHERE hd.id = %s
        """, (hasil_id,))
        data = cur.fetchone()

        if not data:
            cur.close(); conn.close()
            flash("Data diagnosa tidak ditemukan.", "danger")
            return redirect(url_for("admin.riwayat_diagnosa"))

        # ambil gejala penyakit
        cur.execute("""
            SELECT g.idGejala, g.namaGejala
            FROM Aturan_Tabel a
            JOIN Gejala_Tabel g ON g.idGejala = a.idGejala
            WHERE a.idPenyakit = %s
            ORDER BY g.idGejala
        """, (data["penyakitId"],))
        gejala = cur.fetchall()
        cur.close(); conn.close()

        return render_template("admin/detail_hasil.html",
                               data=data, gejala=gejala)


    def hasil_terakhir_user(self):
        user_id = session.get("user_id")
        if not user_id:
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur  = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT hd.*, p.namaPenyakit
            FROM HasilDiagnosa_Tabel hd
            JOIN Penyakit_Tabel p ON p.idPenyakit = hd.penyakitId
            WHERE hd.userId = %s
            ORDER BY hd.tanggal DESC
            LIMIT 1
        """, (user_id,))
        data = cur.fetchone()
        #cur.close(); conn.close()

        if not data:
            flash("Belum ada hasil diagnosa.", "warning")
            return redirect(url_for("user.dashboard_user"))

        cur.execute("""
            SELECT g.idGejala, g.namaGejala
            FROM Aturan_Tabel a
            JOIN Gejala_Tabel g ON g.idGejala = a.idGejala
            WHERE a.idPenyakit = %s
            ORDER BY g.idGejala""",
            (data["penyakitId"],))
        gejala = cur.fetchall()

        cur.close(); conn.close()

        return render_template("user/hasil_terakhir.html", data=data, gejala=gejala)


    
