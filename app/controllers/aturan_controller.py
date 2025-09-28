from flask import render_template, redirect, url_for, session, request, flash
from app.config import get_connection
from app.models.aturan import Aturan
from app.models.penyakit import Penyakit
from app.models.gejala import Gejala

class AturanController:
    def lihatAturan(self):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur = conn.cursor(dictionary=True)

        cur.execute("""
            SELECT 
                SUBSTRING_INDEX(MIN(a.idAturan), '-', 1) AS idAturan,
                GROUP_CONCAT(g.kodeGejala ORDER BY g.kodeGejala SEPARATOR ', ') AS daftarGejala,
                p.idPenyakit, p.kodePenyakit, p.namaPenyakit, p.deskripsi
            FROM Aturan_Tabel a
            JOIN Gejala_Tabel g ON g.idGejala = a.idGejala
            JOIN Penyakit_Tabel p ON p.idPenyakit = a.idPenyakit
            GROUP BY a.idPenyakit
            ORDER BY p.kodePenyakit
        """)

        rows = cur.fetchall()
        cur.close(); conn.close()

        data = []
        for r in rows:
            penyakit = Penyakit(r["idPenyakit"], r["kodePenyakit"], r["namaPenyakit"], r["deskripsi"])
            daftar_gejala = r["daftarGejala"].split(", ")
            aturan = Aturan(r["idAturan"], daftar_gejala, penyakit)
            data.append(aturan)

        return render_template("admin/aturan_index.html", aturan=data)
    

    def buatAturan(self):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur = conn.cursor(dictionary=True)

        if request.method == "POST":
            id_penyakit = request.form.get("idPenyakit")
            gejala_terpilih = request.form.getlist("gejala")

            if not id_penyakit or not gejala_terpilih:
                flash("Pilih penyakit dan minimal 1 gejala!", "danger")
                return redirect(url_for("admin.buat_aturan"))

            # ambil jumlah aturan yang sudah ada untuk penyakit tersebut
            cur.execute("SELECT COUNT(*) AS jumlah FROM Aturan_Tabel WHERE idPenyakit = %s", (id_penyakit,))
            jumlah = cur.fetchone()["jumlah"]

            for i, id_gejala in enumerate(gejala_terpilih, start=1):
                id_aturan = f"R{id_penyakit[1:]}-{i}"
                cur.execute("""
                    INSERT INTO Aturan_Tabel (idAturan, idPenyakit, idGejala)
                    VALUES (%s, %s, %s)
                """, (id_aturan, id_penyakit, id_gejala))

            conn.commit()
            cur.close(); conn.close()

            flash("Aturan berhasil dibuat.", "success")
            return redirect(url_for("admin.lihatAturan"))

        # GET: tampilkan penyakit yg belum punya aturan dan daftar gejala
        cur.execute("""
            SELECT * FROM Penyakit_Tabel 
            WHERE idPenyakit NOT IN (SELECT DISTINCT idPenyakit FROM Aturan_Tabel)
        """)
        penyakit_baru = cur.fetchall()

        cur.execute("SELECT * FROM Gejala_Tabel ORDER BY kodeGejala")
        gejala = cur.fetchall()

        cur.close(); conn.close()

        if not penyakit_baru:
            flash("Semua penyakit sudah memiliki aturan.", "warning")
            return redirect(url_for("admin.lihatAturan"))

        return render_template("admin/aturan_form.html", penyakit=penyakit_baru, gejala=gejala)


    def editAturan(self, idPenyakit):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur = conn.cursor(dictionary=True)

        if request.method == "POST":
            gejala_terpilih = request.form.getlist("gejala")
            if not gejala_terpilih:
                flash("Pilih minimal 1 gejala!", "danger")
                return redirect(url_for("admin.edit_aturan", idPenyakit=idPenyakit))

            # Hapus aturan lama
            cur.execute("DELETE FROM Aturan_Tabel WHERE idPenyakit = %s", (idPenyakit,))

            # Tambah ulang aturan baru
            for i, id_gejala in enumerate(gejala_terpilih, start=1):
                id_aturan = f"R{idPenyakit[1:]}-{i}"
                cur.execute("""
                    INSERT INTO Aturan_Tabel (idAturan, idPenyakit, idGejala)
                    VALUES (%s, %s, %s)
                """, (id_aturan, idPenyakit, id_gejala))

            conn.commit()
            cur.close(); conn.close()
            flash("Aturan berhasil diperbarui.", "success")
            return redirect(url_for("admin.lihatAturan"))

        # GET → ambil data penyakit & gejala & yang terpilih
        cur.execute("SELECT * FROM Penyakit_Tabel WHERE idPenyakit = %s", (idPenyakit,))
        penyakit = cur.fetchone()

        cur.execute("SELECT * FROM Gejala_Tabel ORDER BY kodeGejala")
        gejala = cur.fetchall()

        cur.execute("SELECT idGejala FROM Aturan_Tabel WHERE idPenyakit = %s", (idPenyakit,))
        hasil = cur.fetchall()
        gejala_terpilih = [g["idGejala"] for g in hasil]

        cur.close(); conn.close()

        return render_template("admin/aturan_form.html", 
            mode="edit", 
            penyakit=penyakit, 
            gejala=gejala,
            gejala_terpilih=gejala_terpilih
        )


    def hapusAturan(self, idPenyakit):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur = conn.cursor()

        try:
            cur.execute("DELETE FROM Aturan_Tabel WHERE idPenyakit = %s", (idPenyakit,))
            conn.commit()
            flash("Aturan berhasil dihapus.", "success")
        except Exception as e:
            conn.rollback()
            flash("Gagal menghapus aturan: " + str(e), "danger")
        finally:
            cur.close(); conn.close()

        return redirect(url_for("admin.lihatAturan"))
