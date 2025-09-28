import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="spk_project"  
    )

if __name__ == "__main__":
    try:
        conn = get_connection()
        if conn.is_connected():
            print("Berhasil terkoneksi ke database!")
        conn.close()
    except mysql.connector.Error as err:
        print(f"Gagal terkoneksi ke database: {err}")