# app/controllers/forward_chaining_engine.py
from typing import List, Optional
from app.config import get_connection

class ForwardChainingEngine:
    """
    Menjalankan inferensi forward-chaining berbasis tabel:
      Gejala_Tabel, Penyakit_Tabel, Aturan_Tabel
    """
    def inferensi(self, input_gejala: List[str]) -> Optional[str]:
        if not input_gejala:
            return None

        conn = get_connection()
        cur  = conn.cursor(dictionary=True)

        # SQL: untuk setiap penyakit, hitung
        #  - total_gejala = semua baris aturan milik penyakit tsb
        #  - cocok        = baris aturan yg gejalanya ada di input
        placeholders = ",".join(["%s"] * len(input_gejala))
        query = f"""
            SELECT idPenyakit,
                   COUNT(*)            AS total_gejala,
                   SUM(idGejala IN ({placeholders})) AS cocok
            FROM Aturan_Tabel
            GROUP BY idPenyakit
            HAVING cocok = total_gejala
                   AND cocok > 0
        """
        cur.execute(query, input_gejala)

        kandidat = cur.fetchone()   # ambil satu penyakit pertama yg cocok
        cur.close(); conn.close()

        if kandidat:
            return kandidat["idPenyakit"]    # terdiagnosa
        return None