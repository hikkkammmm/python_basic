tasks = []

def tampilkan_tasks():
    print("\n" + "═" * 50)
    if not tasks:
        print("📭  Belum ada tugas! To-do list masih kosong ya~")
    else:
        print("📋  DAFTAR TUGAS KAMU HARI INI:")
        for i, task in enumerate(tasks, start=1):
            status = "✅" if "(selesai)" in task.lower() else "⏳"
            print(f"   \033[93m{i}.\033[0m {status} {task}")
    print("═" * 50 + "\n")

def tambah_task():
    task_baru = input("\033[92m➕  Masukkan tugas baru: \033[0m").strip()
    if task_baru:
        tasks.append(task_baru)
        print(f"\033[92m✓ Tugas '{task_baru}' berhasil ditambahkan!\033[0m\n")
    else:
        print("\033[91m✗ Tugas tidak boleh kosong!\033[0m\n")

def hapus_task():
    tampilkan_tasks()
    if tasks:
        try:
            nomor = int(input("\033[91m➖  Masukkan nomor tugas yang ingin dihapus: \033[0m"))
            if 1 <= nomor <= len(tasks):
                task_dihapus = tasks.pop(nomor - 1)
                print(f"\033[91m🗑️  Tugas '{task_dihapus}' berhasil dihapus!\033[0m\n")
            else:
                print("\033[91m✗ Nomor tidak valid!\033[0m\n")
        except ValueError:
            print("\033[91m✗ Masukkan angka yang benar!\033[0m\n")

# Menu utama
while True:
    print("\033[1;96m" + r"""
    ╔══════════════════════════════════════════╗
    ║                                          ║
    ║        🌟 TO-DO LIST CANTIK 🌟          ║
    ║                                          ║
    ╚══════════════════════════════════════════╝
    """)
    print("\033[1;94mPilih menu:\033[0m")
    print("   1. 📋 Lihat daftar tugas")
    print("   2. ➕ Tambah tugas")
    print("   3. ➖ Hapus tugas")
    print("   4. 🚪 Keluar\n")
    
    pilihan = input("\033[1;93mMasukkan pilihan (1-4): \033[0m").strip()
    
    if pilihan == "1":
        tampilkan_tasks()
    elif pilihan == "2":
        tambah_task()
    elif pilihan == "3":
        hapus_task()
    elif pilihan == "4":
        print("\033[1;95mTerima kasih! Semangat ngerjain tugasnya ya 💪 Sampai jumpa! 👋\033[0m")
        break
    else:
        print("\033[91mPilihan salah, coba lagi ya!\033[0m\n")