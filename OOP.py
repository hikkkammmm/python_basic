class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

    def tampilkan_data(self):
        print("Nama:", self.nama)
        print("NIM :", self.nim)


class MahasiswaNilai(Mahasiswa):
    def __init__(self, nama, nim, tugas, uts, uas):
        super().__init__(nama, nim)
        self.__tugas = tugas
        self.__uts = uts
        self.__uas = uas

    def hitung_nilai_akhir(self):
        return (0.3 * self.__tugas) + (0.3 * self.__uts) + (0.4 * self.__uas)

    def tampilkan_data(self):
        super().tampilkan_data()
        print("Nilai Akhir:", self.hitung_nilai_akhir())


# ===== PROGRAM UTAMA =====
if __name__ == "__main__":
    mhs = MahasiswaNilai("Ulul Hikam", "202301001", 80, 75, 85)
    mhs.tampilkan_data()
