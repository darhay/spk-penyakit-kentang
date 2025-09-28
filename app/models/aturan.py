from app.models.penyakit import Penyakit

class Aturan:
    def __init__(self, idAturan, daftarGejala, penyakit: Penyakit):
        self.idAturan = idAturan
        self.daftarGejala = daftarGejala  # list of strings (e.g. ["G001", "G002"])
        self.penyakit = penyakit
