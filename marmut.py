import random

print("🐹 SELAMAT DATANG DI GAME TEBAK MARMUT! 🐹")
print("Aku adalah marmut imut yang lagi sembunyi di salah satu kandang nomor 1 sampai 20.")
print("Coba tebak di kandang nomor berapa aku sembunyi ya!")
print("Aku akan kasih hint kalau tebakanmu terlalu tinggi atau rendah.\n")

# Marmut pilih tempat sembunyi secara random
kandang_marmut = random.randint(1, 5)
tebakan = 0
jumlah_tebakan = 0

while tebakan != kandang_marmut:
    # Minta input dari pemain
    tebakan_input = input("Masukkan tebakanmu (1-5): ")
    
    # Cek apakah input valid
    if not tebakan_input.isdigit():
        print("Eh, masukkan angka dong! Jangan huruf atau simbol ya 😅\n")
        continue
    
    tebakan = int(tebakan_input)
    jumlah_tebakan += 1
    
    if tebakan < 1 or tebakan > 5:
        print("Kandang cuma ada dari 1 sampai 5 loh! Tebak lagi ya.\n")
    elif tebakan < kandang_marmut:
        print("Wheek wheek! Terlalu rendah! Aku sembunyi lebih atas nih! 📈\n")
    elif tebakan > kandang_marmut:
        print("Wheek! Terlalu tinggi! Aku lebih bawah kok! 📉\n")
    else:
        print(f"Yayyy! Kamu menemukanku di kandang nomor {kandang_marmut}! 🎉🐹")
        print(f"Kamu berhasil hanya dalam {jumlah_tebakan} kali tebakan. Keren banget!")
        print("Makasih ya sudah main bareng aku. Mau main lagi? Jalankan ulang programnya aja! 😘")

print("\nDadah! 🐾")