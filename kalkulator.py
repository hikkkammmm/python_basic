import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def tampilkan_menu():
    clear_screen()
    print("=" * 40)
    print("    KALKULATOR SEDERHANA PYTHON    ".center(40))
    print("=" * 40)
    print("Pilih operasi yang diinginkan:")
    print("  1. Penjumlahan (+)")
    print("  2. Pengurangan (-)")
    print("  3. Perkalian   (×)")
    print("  4. Pembagian   (÷)")
    print("-" * 40)

while True:
    tampilkan_menu()
    
    # Input pilihan operasi dengan validasi
    while True:
        try:
            pilihan = int(input("Masukkan nomor operasi (1-4): "))
            if pilihan in [1, 2, 3, 4]:
                break
            else:
                print("Pilihan tidak valid! Masukkan angka 1 sampai 4.")
        except ValueError:
            print("Input tidak valid! Masukkan angka saja.")
    
    # Input angka dengan validasi
    while True:
        try:
            angka1 = float(input("\nMasukkan angka pertama : "))
            break
        except ValueError:
            print("Input tidak valid! Masukkan angka yang benar.")
    
    while True:
        try:
            angka2 = float(input("Masukkan angka kedua   : "))
            break
        except ValueError:
            print("Input tidak valid! Masukkan angka yang benar.")
    
    print("-" * 40)
    
    # Proses perhitungan berdasarkan pilihan
    if pilihan == 1:
        hasil = angka1 + angka2
        print(f"Hasil: {angka1} + {angka2} = {hasil}")
    
    elif pilihan == 2:
        hasil = angka1 - angka2
        print(f"Hasil: {angka1} - {angka2} = {hasil}")
    
    elif pilihan == 3:
        hasil = angka1 * angka2
        print(f"Hasil: {angka1} × {angka2} = {hasil}")
    
    elif pilihan == 4:
        if angka2 == 0:
            print("Error: Pembagian dengan nol tidak diperbolehkan!")
        else:
            hasil = angka1 / angka2
            print(f"Hasil: {angka1} ÷ {angka2} = {hasil}")
    
    print("-" * 40)
    
    lanjut = input("\nHitung lagi? (y/t): ").lower()
    if lanjut != "y":
        clear_screen()
        print("=" * 40)
        print(" Terima kasih telah menggunakan kalkulator! ".center(40))
        print("       Sampai jumpa lagi! 😊       ".center(40))
        print("=" * 40)
        break