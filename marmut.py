import random

print("🐹" * 20)
print("   SELAMAT DATANG DI GAME TEBAK MARMUT IMUT! 🐹🥕")
print("   Aku adalah marmut lucu yang sembunyi di kandang nomor 1 sampai 10 saja.")
print("   Coba tebak ya! Aku akan kasih hint wheek wheek~")
print("🐹" * 20)
print()

# Marmut sembunyi
kandang_marmut = random.randint(1, 10)
jumlah_tebakan = 0

while True:
    try:
        tebakan = int(input("🥕 Tebakanmu (1-10): "))
        jumlah_tebakan += 1
        
        if tebakan < 1 or tebakan > 10:
            print("🐹 Eh, kandang cuma 1-10 loh! Tebak lagi ya~ 🐾\n")
            continue
            
        if tebakan < kandang_marmut:
            print("🐹 Wheek wheek! Terlalu rendah! Aku sembunyi lebih atas nih! 📈🥬\n")
        elif tebakan > kandang_marmut:
            print("🐹 Wheeek! Terlalu tinggi! Aku lebih ke bawah kok! 📉🌿\n")
        else:
            print("🎉" * 15)
            print(f"   YAYYY! Kamu menemukanku di kandang nomor {kandang_marmut}! 🐹🎊")
            print(f"   Kamu hebat banget, cuma {jumlah_tebakan} kali tebakan! 🏆")
            if jumlah_tebakan <= 3:
                print("   Wow, kamu jago tebak marmut! Aku popcorning senang nih! 🍿🐹")
            print("🎉" * 15)
            break
            
    except ValueError:
        print("🐹 Masukkan angka aja ya, jangan huruf atau yang lain! 😅\n")

print("\nMakasih sudah main bareng aku! Dadah~ 🐹💕 Mau main lagi? Jalankan ulang programnya!")