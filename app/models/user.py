from app.models.akun import Akun

class User(Akun):
    def __init__(self, idUser, username, password, namaLengkap, tanggalLahir):
        super().__init__(username, password)
        self.id_user = idUser
        self.nama_lengkap = namaLengkap
        self.tanggal_lahir = tanggalLahir

    def login(self):
        pass
