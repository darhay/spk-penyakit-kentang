from flask import render_template, redirect, url_for, session
from app.config import get_connection
from app.models.penyakit import Penyakit
from flask import request, flash

class PenyakitController:
    def listPenyakit(self):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM Penyakit_Tabel ORDER BY idPenyakit")
        rows = cur.fetchall()
        cur.close(); conn.close()

        data = [Penyakit(**row) for row in rows]
        return render_template("admin/penyakit_index.html", penyakit=data)
    

    def generate_kode_penyakit(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT kodePenyakit FROM Penyakit_Tabel ORDER BY kodePenyakit DESC LIMIT 1")
        last = cur.fetchone()
        cur.close(); conn.close()

        if last and last[0].startswith("P"):
            num = int(last[0][1:]) + 1
        else:
            num = 1
        return f"P{num:03d}"
    

    def tambahPenyakit(self):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        if request.method == "POST":
            kode       = request.form["kodePenyakit"]
            nama       = request.form["namaPenyakit"]
            deskripsi  = request.form["deskripsi"]
            p = Penyakit(idPenyakit=kode, kodePenyakit=kode, namaPenyakit=nama, deskripsi=deskripsi)

            conn = get_connection()
            cur = conn.cursor()
            try:
                cur.execute("""
                    INSERT INTO Penyakit_Tabel (idPenyakit, kodePenyakit, namaPenyakit, deskripsi)
                    VALUES (%s, %s, %s, %s)
                """, (p.idPenyakit, p.kodePenyakit, p.namaPenyakit, p.deskripsi))
                conn.commit()
                flash("Penyakit berhasil ditambahkan.", "success")
                return redirect(url_for("admin.list_penyakit"))
            except Exception as e:
                conn.rollback()
                flash("Gagal menambahkan penyakit: " + str(e), "danger")
            finally:
                cur.close(); conn.close()

        # GET request → tampilkan form
        kode_baru = self.generate_kode_penyakit()
        return render_template("admin/penyakit_form.html", mode="tambah", kode=kode_baru)
    

    def editPenyakit(self, idPenyakit):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur = conn.cursor(dictionary=True)

        if request.method == "POST":
            kode       = request.form["kodePenyakit"]
            nama       = request.form["namaPenyakit"]
            deskripsi  = request.form["deskripsi"]

            try:
                cur.execute("""
                    UPDATE Penyakit_Tabel
                    SET kodePenyakit = %s, namaPenyakit = %s, deskripsi = %s
                    WHERE idPenyakit = %s
                """, (kode, nama, deskripsi, idPenyakit))
                conn.commit()
                flash("Penyakit berhasil diperbarui.", "success")
                return redirect(url_for("admin.list_penyakit"))
            except Exception as e:
                conn.rollback()
                flash("Gagal mengedit penyakit: " + str(e), "danger")

        # GET → ambil data
        cur.execute("SELECT * FROM Penyakit_Tabel WHERE idPenyakit = %s", (idPenyakit,))
        row = cur.fetchone()
        cur.close(); conn.close()

        if not row:
            flash("Data penyakit tidak ditemukan.", "warning")
            return redirect(url_for("admin.list_penyakit"))

        penyakit = Penyakit(**row)
        return render_template("admin/penyakit_form.html", mode="edit", data=penyakit)
    

    def hapusPenyakit(self, idPenyakit):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur = conn.cursor()

        try:
            cur.execute("DELETE FROM Penyakit_Tabel WHERE idPenyakit = %s", (idPenyakit,))
            conn.commit()
            flash("Penyakit berhasil dihapus.", "success")
        except Exception as e:
            conn.rollback()
            flash("Gagal menghapus penyakit: " + str(e), "danger")
        finally:
            cur.close(); conn.close()

        return redirect(url_for("admin.list_penyakit"))



