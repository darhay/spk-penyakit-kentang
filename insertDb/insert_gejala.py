import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import mysql.connector
from app.config import get_connection

# Data gejala (kodeGejala, namaGejala, idGejala, deskripsi, kategori)
gejala_data = [
    ("G001", "Daun keriput dan kerdil", "G001", "", ""),
    ("G002", "Daun layu atau tanaman layu", "G002", "", ""),
    ("G003", "Daun membentuk gulungan atau membentuk kepompong", "G003", "", ""),
    ("G004", "Umbi bercak cokelat jika dibelah atau berlubang", "G004", "", ""),
    ("G005", "Daun menjadi cokelat atau merah kecokelatan", "G005", "", ""),
    ("G006", "Daun keperak-perakan hingga kuning", "G006", "", ""),
    ("G007", "Daun berlubang", "G007", "", ""),
    ("G008", "Daun terdapat spora bercak putih", "G008", "", ""),
    ("G009", "Daun bercak luka berwarna cokelat hingga busuk", "G009", "", ""),
    ("G010", "Pangkal batang tanaman mengering", "G010", "", ""),
    ("G011", "Umbi bercak hitam jika dibelah", "G011", "", ""),
    ("G012", "Bentuk umbi mengerut atau kering", "G012", "", ""),
    ("G013", "Pangkal batang tanaman berwarna cokelat atau berlendir hingga membusuk", "G013", "", ""),
    ("G014", "Daging umbi jika dibelah membentuk cincin berwarna cokelat hingga busuk", "G014", "", ""),
    ("G015", "Daun bercak kuning - cokelat membentuk cincin", "G015", "", ""),
    ("G016", "Tanaman tidak tumbuh normal atau menjadi kerdil", "G016", "", ""),
    ("G017", "Daun berwarna kuning hingga layu", "G017", "", ""),
    ("G018", "Umbi busuk lunak dan berair", "G018", "", ""),
    ("G019", "Terdapat sista (berbentuk seperti puru) kuning pada perakaran", "G019", "", ""),
    ("G020", "Percabangan akar tidak normal atau membengkak berbentuk puru", "G020", "", ""),
    ("G021", "Bobot umbi mengecil tidak normal", "G021", "", ""),
    ("G022", "Bentuk umbi terdapat puru atau membentuk bintil", "G022", "", ""),
    ("G023", "Percabangan akar tidak normal (bengkak)", "G023", "", "")
]

try:
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO Gejala_Tabel (kodeGejala, namaGejala, idGejala, deskripsi, kategori)
        VALUES (%s, %s, %s, %s, %s)
    """

    cursor.executemany(query, gejala_data)
    conn.commit()

    print(f"Berhasil memasukkan {cursor.rowcount} data gejala.")
except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    cursor.close()
    conn.close()
