from abc import ABC, abstractmethod
class Menu(ABC):
    @abstractmethod
    def harga(self) -> float: pass
class Makanan(Menu):
    def __init__(self, nama: str, h: float):
        self.nama, self.h = nama, h
    def harga(self) -> float: return self.h
class Minuman(Menu):
    def __init__(self, nama: str, h: float):
        self.nama, self.h = nama, h
    def harga(self) -> float: return self.h
def tambah_pesanan(pesanan: list[Menu], item: Menu) -> list[Menu]:
    pesanan.append(item)
    return pesanan
def total_pesanan(pesanan: list[Menu]) -> float:
    return sum(item.harga() for item in pesanan)
def main():
    pesanan: list[Menu] = []
    tambah_pesanan(pesanan, Makanan("Nasi Kucing", 5000))
    tambah_pesanan(pesanan, Minuman("Es Teh", 4000))
    print(f"Total: {total_pesanan(pesanan)}")
main()







