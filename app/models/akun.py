from abc import ABC, abstractmethod

class Akun(ABC):
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password

    @abstractmethod
    def login(self):
        pass
