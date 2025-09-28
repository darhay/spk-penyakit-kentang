from flask import render_template, redirect, url_for, session
from flask import request, flash
from app.config import get_connection
from app.models.gejala import Gejala

class GejalaController:
    def list_gejala(self):
        # Pastikan hanya admin
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM Gejala_Tabel ORDER BY idGejala")
        rows = cur.fetchall()
        data = [Gejala(**row) for row in rows]
        cur.close(); conn.close()

        return render_template("admin/gejala_index.html", gejala=data)
    

    def generate_kode_gejala(self):
        conn = get_connection()
        cur  = conn.cursor()
        cur.execute("SELECT kodeGejala FROM Gejala_Tabel ORDER BY kodeGejala DESC LIMIT 1")
        last = cur.fetchone()
        cur.close(); conn.close()

        if last and last[0].startswith("G"):
            num = int(last[0][1:]) + 1
        else:
            num = 1
        return f"G{num:03d}"
    

    def tambahGejala(self):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        if request.method == "POST":
            kode      = request.form["kodeGejala"]
            nama      = request.form["namaGejala"]
            deskripsi = request.form["deskripsi"]
            kategori  = request.form["kategori"]

            g = Gejala(idGejala=kode, kodeGejala=kode, namaGejala=nama,
               deskripsi=deskripsi, kategori=kategori)

            conn = get_connection()
            cur  = conn.cursor()
            try:
                # ID sama dengan kode (bisa disesuaikan)
                cur.execute("""
                    INSERT INTO Gejala_Tabel (idGejala, kodeGejala, namaGejala, deskripsi, kategori)
                    VALUES (%s, %s, %s, %s, %s)
                """, (g.idGejala, g.kodeGejala, g.namaGejala, g.deskripsi, g.kategori))
                conn.commit()
                flash("Gejala berhasil ditambahkan.", "success")
                return redirect(url_for("admin.list_gejala"))
            except Exception as e:
                conn.rollback()
                flash("Gagal menambahkan gejala: " + str(e), "danger")
            finally:
                cur.close(); conn.close()

        # GET request → tampilkan form tambah
        kode_baru = self.generate_kode_gejala()
        return render_template("admin/gejala_form.html", mode="tambah", kode=kode_baru)
    

    def editGejala(self, idGejala):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur = conn.cursor(dictionary=True)

        if request.method == "POST":
            kode      = request.form["kodeGejala"]
            nama      = request.form["namaGejala"]
            deskripsi = request.form["deskripsi"]
            kategori  = request.form["kategori"]

            try:
                cur.execute("""
                    UPDATE Gejala_Tabel
                    SET kodeGejala = %s, namaGejala = %s, deskripsi = %s, kategori = %s
                    WHERE idGejala = %s
                """, (kode, nama, deskripsi, kategori, idGejala))
                conn.commit()
                flash("Gejala berhasil diperbarui.", "success")
                return redirect(url_for("admin.list_gejala"))
            except Exception as e:
                conn.rollback()
                flash("Gagal mengedit gejala: " + str(e), "danger")

        # GET: ambil data gejala
        cur.execute("SELECT * FROM Gejala_Tabel WHERE idGejala = %s", (idGejala,))
        data = cur.fetchone()
        cur.close(); conn.close()

        if not data:
            flash("Data gejala tidak ditemukan.", "warning")
            return redirect(url_for("admin.list_gejala"))

        return render_template("admin/gejala_form.html", mode="edit", data=data)
    

    def hapusGejala(self, idGejala):
        if session.get("role") != "admin":
            return redirect(url_for("auth.login"))

        conn = get_connection()
        cur  = conn.cursor()

        try:
            # hapus dari database
            cur.execute("DELETE FROM Gejala_Tabel WHERE idGejala = %s", (idGejala,))
            conn.commit()
            flash("Gejala berhasil dihapus.", "success")
        except Exception as e:
            conn.rollback()
            flash("Gagal menghapus gejala: " + str(e), "danger")
        finally:
            cur.close(); conn.close()

        return redirect(url_for("admin.list_gejala"))


