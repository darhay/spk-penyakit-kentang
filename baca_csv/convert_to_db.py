import csv
import os

# Mapping gejala teks ke kode gejala
gejala_mapping = {
    "Daun keriput dan kerdil": "G001",
    "Daun layu atau tanaman layu": "G002",
    "Daun membentuk gulungan atau membentuk kepompong": "G003",
    "Umbi bercak cokelat jika dibelah atau berlubang": "G004",
    "Daun menjadi cokelat atau merah kecokelatan": "G005",
    "Daun keperak-perakan hingga kuning": "G006",
    "Daun berlubang": "G007",
    "Daun terdapat spora bercak putih": "G008",
    "Daun bercak luka berwarna cokelat hingga busuk": "G009",
    "Pangkal batang tanaman mengering": "G010",
    "Umbi bercak hitam jika dibelah": "G011",
    "Bentuk umbi mengerut atau kering": "G012",
    "Pangkal batang tanaman berwarna cokelat atau berlendir hingga membusuk": "G013",
    "Daging umbi jika dibelah membentuk cincin berwarna cokelat hingga busuk": "G014",
    "Daun bercak kuning - cokelat membentuk cincin": "G015",
    "Tanaman tidak tumbuh normal atau menjadi kerdil": "G016",
    "Daun berwarna kuning hingga layu": "G017",
    "Umbi busuk lunak dan berair": "G018",
    "Terdapat sista (berbentuk seperti puru) kuning pada perakaran": "G019",
    "Percabangan akar tidak normal atau membengkak berbentuk puru": "G020",
    "Bobot umbi mengecil tidak normal": "G021",
    "Bentuk umbi terdapat puru atau membentuk bintil": "G022",
    "Percabangan akar tidak normal (bengkak)": "G023"
}

# Dapatkan path absolut ke folder script
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'dataset penyakit kentang.csv')  # Sesuaikan dengan nama file sebenarnya

# Periksa apakah file ada
if not os.path.exists(csv_path):
    print(f"Error: File tidak ditemukan di: {csv_path}")
    print("Pastikan:")
    print("1. File CSV ada di folder yang sama dengan script ini")
    print("2. Nama file persis sama (termasuk huruf besar/kecil)")
    print(f"Daftar file di folder ini: {os.listdir(script_dir)}")
    exit()

# Baca file CSV
try:
    with open(csv_path, mode='r', encoding='utf-8') as file:
        csv_reader = csv.DictReader(file)
        data = list(csv_reader)
        
    # Generate output dengan ID Aturan unik
    output_lines = []
    for row in data:
        base_id_aturan = row['ID Aturan']  # Contoh: 'R1'
        id_penyakit = f"P{int(base_id_aturan[1:]):03d}"  # Format: 'P001'
        
        gejala_list = [g.strip() for g in row['Gejala'].split(',')]
        
        for i, gejala_text in enumerate(gejala_list, start=1):
            id_aturan = f"{base_id_aturan}-{i}"  # Contoh: 'R1-1', 'R1-2', dst.
            id_gejala = gejala_mapping.get(gejala_text, 'G000')
            output_lines.append(f"('{id_aturan}', '{id_penyakit}', '{id_gejala}'),")

    # Simpan ke file txt
    output_path = os.path.join(script_dir, 'output_aturan_unik.txt')
    with open(output_path, 'w', encoding='utf-8') as txt_file:
        txt_file.write("\n".join(output_lines))

    print(f"File berhasil diproses. Output disimpan di: {output_path}")
    print(f"Total baris: {len(output_lines)}")

except Exception as e:
    print(f"Error saat memproses file: {str(e)}")