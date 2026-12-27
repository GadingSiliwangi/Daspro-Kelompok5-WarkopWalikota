# Sistem Kasir CLI Warkop Walikota (Kelompok 5)
# Repositori: Daspro-Kelompok5-WarkopWalikota
# 1. Gading Siliwangi (Ketua) NIM: 266250109
# 2. Nail Al Gifari NIM: 266250111
# 3. Moh. Fahri NIM: 266250111

# 1: Data Menu Awal (Gading Siliwangi)
gading_kode_menu = [1, 2, 3, 4]
gading_nama_menu = [
    "Kopi Susu Gula Aren",
    "Es Teh Tarik",
    "Pisang Epe Cokelat Keju",
    "Jalangkote (isi 3)"
]
gading_kategori_menu = [
    "Minuman Dingin",
    "Minuman Dingin",
    "Makanan",
    "Makanan"
]
gading_harga_menu = [15000, 12000, 18000, 10000]
gading_stok_menu = [10, 8, 5, 12]

# Pembuat: Gading Siliwangi (Ketua) NIM: 266250109
# perulangan pemesanan, validasi input, tampilan stok, dan pengurangan stok 
def gading_proses_pesanan():
    gading_subtotal = 0
    gading_total_minuman = 0
    gading_jumlah_minuman = 0
    gading_pesan_nama = []
    gading_pesan_jumlah = []
    gading_pesan_harga = []
    gading_pesan_subtotal = []
    gading_pesan_lagi = True

    while gading_pesan_lagi:
        gading_ada_stok = False
        print("\nDaftar Menu Warkop Walikota:")
        for gading_i in range(len(gading_kode_menu)):
            if gading_stok_menu[gading_i] == 0:
                gading_teks_stok = "HABIS"
            else:
                gading_teks_stok = str(gading_stok_menu[gading_i])
                gading_ada_stok = True
            print(
                "  "
                + str(gading_kode_menu[gading_i])
                + ". "
                + gading_nama_menu[gading_i]
                + " | "
                + gading_kategori_menu[gading_i]
                + " | Rp "
                + str(gading_harga_menu[gading_i])
                + " | Stok: "
                + gading_teks_stok
            )
        print("  0. Selesai Memesan")

 if not gading_ada_stok:
            print("Maaf, seluruh stok menu sudah HABIS.")
            break

        gading_input_kode = input("Masukkan kode menu (0 untuk selesai): ").strip()
        if not gading_input_kode.isdigit():
            print("Kode menu harus berupa angka yang valid.")
            continue

        gading_kode_pilih = int(gading_input_kode)
        if gading_kode_pilih == 0:
            break

        gading_indeks = -1
        for gading_i in range(len(gading_kode_menu)):
            if gading_kode_menu[gading_i] == gading_kode_pilih:
                gading_indeks = gading_i

        if gading_indeks == -1:
            print("Kode menu tidak tersedia. Silakan pilih sesuai daftar.")
            continue

        if gading_stok_menu[gading_indeks] == 0:
            print("Maaf, " + gading_nama_menu[gading_indeks] + " sudah HABIS.")
            continue

        gading_input_jumlah = input("Masukkan jumlah porsi: ").strip()
        if not gading_input_jumlah.isdigit():
            print("Jumlah porsi harus berupa angka bulat positif.")
            continue
