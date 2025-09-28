# app/models/hasil_diagnosa.py
from datetime import datetime
class HasilDiagnosa:
    def __init__(self, id, userId, penyakitId, tanggal=None):
        self.id = id
        self.user_id = userId
        self.penyakit_id = penyakitId
        self.tanggal = tanggal or datetime.now()
