import json
import os
from datetime import datetime

FILE_DATA = "keuangan_pribadi.json"

def load_data():
    if os.path.exists(FILE_DATA):
        try:
            with open(FILE_DATA, "r") as f:
                return json.load(f)
        except:
            return {"transaksi": [], "saldo_awal": 0}
    else:
        return {"transaksi": [], "saldo_awal": 0}

def save_data(data):
    with open(FILE_DATA, "w") as f:
        json.dump(data, f, indent=4)

def tambah_transaksi(data):
    try:
        jumlah = float(input("Masukkan jumlah (positif untuk pemasukan, negatif untuk pengeluaran): "))
        kategori = input("Masukkan kategori (misal: Gaji, Makan, Transport): ").strip()
        deskripsi = input("Masukkan deskripsi (opsional): ").strip()
        tanggal = input(f"Masukkan tanggal (YYYY-MM-DD, kosongkan untuk hari ini {datetime.now().strftime('%Y-%m-%d')}): ").strip()
        if not tanggal:
            tanggal = datetime.now().strftime("%Y-%m-%d")
        
        transaksi = {
            "tanggal": tanggal,
            "jumlah": jumlah,
            "kategori": kategori,
            "deskripsi": deskripsi
        }
        data["transaksi"].append(transaksi)
        save_data(data)
        print("Transaksi berhasil ditambahkan!")
    except ValueError:
        print("Error: Jumlah harus berupa angka!")

def lihat_transaksi(data):
    if not data["transaksi"]:
        print("Belum ada transaksi.")
        return
    
    print("\n--- Riwayat Transaksi ---")
    for i, t in enumerate(sorted(data["transaksi"], key=lambda x: x["tanggal"], reverse=True)):
        jenis = "Pemasukan" if t["jumlah"] > 0 else "Pengeluaran"
        print(f"{i+1}. {t['tanggal']} | {jenis} | Rp {abs(t['jumlah']):,.0f} | {t['kategori']} | {t['deskripsi']}")

def hitung_saldo(data):
    saldo = data["saldo_awal"]
    for t in data["transaksi"]:
        saldo += t["jumlah"]
    return saldo

def ringkasan_bulanan(data):
    bulan = input("Masukkan bulan dan tahun (format YYYY-MM, kosongkan untuk bulan ini): ").strip()
    if not bulan:
        bulan = datetime.now().strftime("%Y-%m")
    
    pemasukan = pengeluaran = 0
    for t in data["transaksi"]:
        if t["tanggal"].startswith(bulan):
            if t["jumlah"] > 0:
                pemasukan += t["jumlah"]
            else:
                pengeluaran += abs(t["jumlah"])
    
    print(f"\n--- Ringkasan Bulan {bulan} ---")
    print(f"Total Pemasukan : Rp {pemasukan:,.0f}")
    print(f"Total Pengeluaran: Rp {pengeluaran:,.0f}")
    print(f"Saldo Bersih    : Rp {pemasukan - pengeluaran:,.0f}")

def set_saldo_awal(data):
    try:
        saldo_baru = float(input("Masukkan saldo awal baru: "))
        data["saldo_awal"] = saldo_baru
        save_data(data)
        print("Saldo awal berhasil diupdate!")
    except ValueError:
        print("Error: Harus berupa angka!")

def hapus_transaksi(data):
    lihat_transaksi(data)
    if not data["transaksi"]:
        return
    try:
        idx = int(input("Masukkan nomor transaksi yang ingin dihapus: ")) - 1
        if 0 <= idx < len(data["transaksi"]):
            del data["transaksi"][idx]
            save_data(data)
            print("Transaksi berhasil dihapus!")
        else:
            print("Nomor tidak valid!")
    except ValueError:
        print("Error: Masukkan angka!")

def main():
    data = load_data()
    
    print("Selamat datang di Aplikasi Manajemen Keuangan Pribadi!")
    
    while True:
        print("\nSaldo Saat Ini: Rp {:,.0f}".format(hitung_saldo(data)))
        print("\nMenu:")
        print("1. Tambah Transaksi")
        print("2. Lihat Riwayat Transaksi")
        print("3. Ringkasan Bulanan")
        print("4. Set Saldo Awal")
        print("5. Hapus Transaksi")
        print("6. Keluar")
        
        pilihan = input("\nPilih menu (1-6): ").strip()
        
        if pilihan == "1":
            tambah_transaksi(data)
        elif pilihan == "2":
            lihat_transaksi(data)
        elif pilihan == "3":
            ringkasan_bulanan(data)
        elif pilihan == "4":
            set_saldo_awal(data)
        elif pilihan == "5":
            hapus_transaksi(data)
        elif pilihan == "6":
            print("Terima kasih! Data telah disimpan.")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()