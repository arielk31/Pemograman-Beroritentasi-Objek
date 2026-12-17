from abc import ABC, abstractmethod

class Layanan(ABC):
    @abstractmethod
    def tarif(self, km: float) -> int:
        pass

class Motor(Layanan):
    def tarif(self, km: float) -> int:
        return int(km * 2500)

class Mobil(Layanan):
    def tarif(self, km: float) -> int:
        return int(km * 5000)

class Driver:
    def __init__(self, nama: str, rating: float, layanan: Layanan) -> None:
        self.nama = nama
        self.rating = rating
        self.layanan = layanan

def urutkan_driver(drivers: list[Driver]) -> list[Driver]:
    return sorted(drivers, key=lambda d: d.rating, reverse=True)
