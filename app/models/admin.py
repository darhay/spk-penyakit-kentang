from app.models.akun import Akun

class Admin(Akun):
    def __init__(self, idAdmin, username, password):
        super().__init__(username, password)
        self.id_admin = idAdmin

    def login(self):
        pass
