import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="spk_project"
    )

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # 1. Tabel pengguna
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS User_Tabel (
            id VARCHAR(10) PRIMARY KEY,
            username VARCHAR(100) NOT NULL,
            password VARCHAR(100) NOT NULL,
            role ENUM('admin', 'user') DEFAULT 'user',
            nama_lengkap VARCHAR(100),
            tanggal_lahir DATE
        )
    """)

    # 2. Tabel gejala
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Gejala_Tabel (
            idGejala VARCHAR(10) PRIMARY KEY,
            kodeGejala VARCHAR(10) UNIQUE,
            namaGejala VARCHAR(200) NOT NULL,
            deskripsi TEXT,
            kategori VARCHAR(200)
        )
    """)

    # 3. Tabel penyakit
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Penyakit_Tabel (
            idPenyakit VARCHAR(10) PRIMARY KEY,
            kodePenyakit VARCHAR(10) UNIQUE,
            namaPenyakit VARCHAR(200),
            deskripsi TEXT
        )
    """)

    # 4. Tabel aturan
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Aturan_Tabel (
            idAturan VARCHAR(10) PRIMARY KEY,
            idPenyakit VARCHAR(10),
            idGejala VARCHAR(10),
            FOREIGN KEY (idPenyakit) REFERENCES Penyakit_Tabel(idPenyakit),
            FOREIGN KEY (idGejala) REFERENCES Gejala_Tabel(idGejala)
        )
    """)

    # 5. Tabel hasil_diagnosa
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS HasilDiagnosa_Tabel (
            id VARCHAR(10) PRIMARY KEY,
            userId VARCHAR(10),
            penyakitId VARCHAR(10),
            tanggal DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (userId) REFERENCES User_Tabel(id),
            FOREIGN KEY (penyakitId) REFERENCES Penyakit_Tabel(idPenyakit)
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Semua tabel berhasil dibuat.")

if __name__ == "__main__":
    create_tables()
