from flask import session, render_template, redirect, url_for
from app.config import get_connection

class BasisPengetahuanController:
    def tampilkan(self):
        # hanya admin
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur  = conn.cursor(dictionary=True)

        # ── gejala
        cur.execute("SELECT idGejala, kodeGejala, namaGejala FROM Gejala_Tabel ORDER BY idGejala")
        gejala = cur.fetchall()

        # ── penyakit
        cur.execute("SELECT idPenyakit, kodePenyakit, namaPenyakit FROM Penyakit_Tabel ORDER BY idPenyakit")
        penyakit = cur.fetchall()

        # ── aturan: join agar mudah dibaca
        cur.execute("""
            SELECT 
                SUBSTRING_INDEX(MIN(a.idAturan), '-', 1) AS idAturan,
                GROUP_CONCAT(g.kodeGejala ORDER BY g.kodeGejala SEPARATOR ', ') AS daftarGejala,
                p.kodePenyakit, p.namaPenyakit
            FROM Aturan_Tabel a
            JOIN Gejala_Tabel g ON g.idGejala = a.idGejala
            JOIN Penyakit_Tabel p ON p.idPenyakit = a.idPenyakit
            GROUP BY a.idPenyakit
            ORDER BY p.kodePenyakit
        """)
        aturan = cur.fetchall()


        cur.close(); conn.close()
        return render_template("admin/basis_pengetahuan.html",
                               gejala=gejala,
                               penyakit=penyakit,
                               aturan=aturan)
