items = {
    1: ["Le Minerale", 4000, 5],
    2: ["Teh Pucuk", 5000, 5],
    3: ["Sprite", 8000, 5],
    4: ["Fanta", 8000, 5],
    5: ["Coca Cola", 8000, 5],
    6: ["Ultra Milk Coklat", 8000, 5],
    7: ["Ultra Milk Strawberry", 8000, 5],
    8: ["Pota Bee", 9000, 5],
    9: ["Cheetos", 10000, 5],
    10: ["Taro", 5000, 5],
    11: ["Pringles", 13000, 5]
}

penjualan = []
PIN_ADMIN = "1234"

qris = """
██████████████████████
█ ████     ████   ████
█ █  █ ██ █  █ ██  █ ██
█ ████ ██ ████ ██ █ ██
█        ██        ████
█ ██ ███ ██ ██████ ██ █
██████ █   █  █ ██  █  █
  ███ █ ████ ██ ██ ███ █
█ ██ █ █  █  ████  █ ██
   ██ ██████████████████
"""

def show_menu():
    print("\nDaftar Barang:")
    print("-"*45)
    print(f"{'No':<4}{'Nama Barang':<25}{'Harga':<10}{'Stok'}")
    print("-"*45)
    for key, val in items.items():
        nama, harga, stok = val
        print(f"{key:<4}{nama:<25}Rp{harga:<8}{stok}")
    print("-"*45)

def customer_beli():
    try:
        kode = int(input("\nPilih nomor barang: "))
        nama, harga, stok = items[kode]
    except:
        print("Pilihan tidak valid")
        return

    if stok <= 0:
        print("Barang habis")
        return

    print("Metode Pembayaran:")
    print("1. Cash")
    print("2. QRIS")
    pay = input("Pilih metode (1/2): ")

    if pay == "1":
        bayar = int(input(f"Masukkan uang (Harga: Rp{harga}): "))
        if bayar < harga:
            print("Uang kurang. Transaksi dibatalkan.")
            return
        kembalian = bayar - harga
        print(f"Transaksi berhasil. Kembalian Rp{kembalian}")

    elif pay == "2":
        print("\nSilakan scan QR berikut:")
        print(qris)
        input("Tekan ENTER setelah pembayaran... ")
        print("Pembayaran berhasil.")
    else:
        print("Pilihan tidak valid")
        return

    items[kode][2] -= 1
    penjualan.append((nama, harga))
    print("Terima kasih telah membeli.")

def admin_restock():
    show_menu()
    try:
        kode = int(input("Pilih barang untuk restock: "))
        jumlah = int(input("Tambah stok berapa: "))
        items[kode][2] += jumlah
        print("Stok berhasil ditambah.")
    except:
        print("Input tidak valid.")

def admin_ubah_harga():
    show_menu()
    try:
        kode = int(input("Pilih barang untuk ubah harga: "))
        harga_baru = int(input("Masukkan harga baru: "))
        items[kode][1] = harga_baru
        print("Harga berhasil diubah.")
    except:
        print("Input tidak valid.")

def admin_tambah_barang():
    nama = input("Nama barang baru: ")
    harga = int(input("Harga barang: "))
    stok = int(input("Stok awal: "))

    nomor_baru = max(items.keys()) + 1
    items[nomor_baru] = [nama, harga, stok]

    print("Barang baru berhasil ditambahkan.")

def admin_hapus_barang():
    show_menu()
    try:
        kode = int(input("Masukkan nomor barang yang ingin dihapus: "))
        del items[kode]
        print("Barang berhasil dihapus.")
    except:
        print("Input tidak valid atau barang tidak ada.")

def admin_laporan():
    if len(penjualan) == 0:
        print("Belum ada transaksi.")
        return

    print("\nLaporan Penjualan:")
    total = 0
    for nama, harga in penjualan:
        print(f"{nama} - Rp{harga}")
        total += harga

    print(f"Total pendapatan: Rp{total}")

def admin_menu():
    pin = input("Masukkan PIN admin: ")
    if pin != PIN_ADMIN:
        print("PIN salah. Kembali ke menu utama.")
        return

    while True:
        print("\nMenu Admin:")
        print("1. Restock barang")
        print("2. Ubah harga barang")
        print("3. Tambah barang baru")
        print("4. Hapus barang")
        print("5. Lihat laporan penjualan")
        print("6. Kembali")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            admin_restock()
        elif pilih == "2":
            admin_ubah_harga()
        elif pilih == "3":
            admin_tambah_barang()
        elif pilih == "4":
            admin_hapus_barang()
        elif pilih == "5":
            admin_laporan()
        elif pilih == "6":
            break
        else:
            print("Pilihan tidak valid.")

while True:
    print("\n=== VENDING MACHINE ===")
    print("1. Customer")
    print("2. Admin")
    print("3. Keluar")
    mode = input("Pilih mode: ")

    if mode == "1":
        while True:
            show_menu()
            customer_beli()
            lagi = input("\nIngin beli lagi? (y/n): ").lower()
            if lagi != "y":
                break

    elif mode == "2":
        admin_menu()

    elif mode == "3":
        print("Terima kasih telah menggunakan vending machine.")
        break

    else:
        print("Pilihan tidak valid.")
