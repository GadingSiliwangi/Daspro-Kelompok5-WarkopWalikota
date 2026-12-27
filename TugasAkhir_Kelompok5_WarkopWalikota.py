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

gading_jumlah_pilih = int(gading_input_jumlah)
        if gading_jumlah_pilih <= 0:
            print("Jumlah porsi minimal 1.")
            continue

        if gading_jumlah_pilih > gading_stok_menu[gading_indeks]:
            print(
                "Stok tidak mencukupi. Sisa stok "
                + gading_nama_menu[gading_indeks]
                + ": "
                + str(gading_stok_menu[gading_indeks])
            )
            continue

        gading_subtotal_item = gading_harga_menu[gading_indeks] * gading_jumlah_pilih
        print(
            "Konfirmasi: "
            + gading_nama_menu[gading_indeks]
            + " x"
            + str(gading_jumlah_pilih)
            + " = Rp "
            + str(gading_subtotal_item)
        )

        gading_konfirmasi = ""
        while gading_konfirmasi != "y" and gading_konfirmasi != "n":
            gading_konfirmasi = input("Tambahkan item ini ke pesanan? (y/n): ").strip().lower()
            if gading_konfirmasi != "y" and gading_konfirmasi != "n":
                print("Input tidak valid. Ketik 'y' atau 'n'.")

        if gading_konfirmasi == "y":
            gading_stok_menu[gading_indeks] = gading_stok_menu[gading_indeks] - gading_jumlah_pilih
            gading_subtotal = gading_subtotal + gading_subtotal_item

            if gading_kategori_menu[gading_indeks] == "Minuman Dingin":
                gading_total_minuman = gading_total_minuman + gading_subtotal_item
                gading_jumlah_minuman = gading_jumlah_minuman + gading_jumlah_pilih

            gading_sudah_ada = -1
            for gading_j in range(len(gading_pesan_nama)):
                if gading_pesan_nama[gading_j] == gading_nama_menu[gading_indeks]:
                    gading_sudah_ada = gading_j

            if gading_sudah_ada != -1:
                gading_pesan_jumlah[gading_sudah_ada] = (
                    gading_pesan_jumlah[gading_sudah_ada] + gading_jumlah_pilih
                )
                gading_pesan_subtotal[gading_sudah_ada] = (
                    gading_pesan_subtotal[gading_sudah_ada] + gading_subtotal_item
                )
            else:
                gading_pesan_nama.append(gading_nama_menu[gading_indeks])
                gading_pesan_jumlah.append(gading_jumlah_pilih)
                gading_pesan_harga.append(gading_harga_menu[gading_indeks])
                gading_pesan_subtotal.append(gading_subtotal_item)

            if gading_stok_menu[gading_indeks] == 0:
                gading_sisa_teks = "HABIS"
            else:
                gading_sisa_teks = str(gading_stok_menu[gading_indeks])
            print(
                "Item ditambahkan. Sisa stok "
                + gading_nama_menu[gading_indeks]
                + ": "
                + gading_sisa_teks
            )
        else:
            print("Item dibatalkan. Stok tidak berkurang.")

        gading_tambah = ""
        while gading_tambah != "y" and gading_tambah != "n":
            gading_tambah = input("Tambah pesanan lain? (y/n): ").strip().lower()
            if gading_tambah != "y" and gading_tambah != "n":
                print("Input tidak valid. Ketik 'y' atau 'n'.")

        if gading_tambah == "n":
            gading_pesan_lagi = False

    return (
        gading_subtotal,
        gading_total_minuman,
        gading_jumlah_minuman,
        gading_pesan_nama,
        gading_pesan_jumlah,
        gading_pesan_harga,
        gading_pesan_subtotal
    )

# Pembuat: Nail Al Gifari NIM: 266250111
# Menghitung diskon khusus (15% jika > 3 gelas), potongan voucher, dan biaya adminnya
def nail_hitung_diskon_biaya(
    nail_subtotal,
    nail_total_minuman,
    nail_jumlah_minuman,
    nail_voucher_valid
):
   
    nail_diskon = 0
    if nail_jumlah_minuman > 3:
        nail_diskon = nail_total_minuman * 15 // 100

    nail_potongan_voucher = 0
    if nail_voucher_valid:
        nail_potongan_voucher = 5000

    nail_sebelum_admin = nail_subtotal - nail_diskon - nail_potongan_voucher
    if nail_sebelum_admin < 0:
        nail_sebelum_admin = 0
        
    if nail_sebelum_admin < 50000:
        nail_biaya_admin = 2500

    nail_total_bayar = nail_sebelum_admin + nail_biaya_admin
    return nail_diskon, nail_potongan_voucher, nail_biaya_admin, nail_total_bayar

# Pembuat: Moh. Fahri NIM: 266250111
# Memvalidasi kode voucher (8 karakter, 'G', inisial nama kapital, dan 4 digit akhir NIM ketua '0109')
def fahri_cek_voucher(fahri_kode, fahri_nama):
    fahri_kode_bersih = fahri_kode.strip()
    fahri_nama_bersih = fahri_nama.strip()

    if len(fahri_kode_bersih) != 8:
        return False
    if len(fahri_nama_bersih) == 0:
        return False
        
    fahri_huruf_awal_ketua = fahri_kode_bersih[0]
    fahri_huruf_awal_pelanggan = fahri_kode_bersih[1]
    fahri_inisial_pelanggan = fahri_nama_bersih[0].upper()
    fahri_nim_ketua = fahri_kode_bersih[2:6]

    if fahri_huruf_awal_ketua != "G":
        return False
    if fahri_huruf_awal_pelanggan < "A" or fahri_huruf_awal_pelanggan > "Z":
        return False
    if fahri_huruf_awal_pelanggan != fahri_inisial_pelanggan:
        return False
    if fahri_nim_ketua != "0109":
        return False

    return True

# Pembuat: Gading Siliwangi, Nail Al Gifari, dan Moh. Fahri
# Tahap 1 (Gading): cetak struk transaksi, Tahap 2 (Nail): simpan ke file mode 'a', Tahap 3 (Fahri): baca rekap harian mode 'r'
def gading_nail_fahri_laporan_harian(
    gading_nail_fahri_mode,
    gading_nama="",
    gading_pesan_nama=None,
    gading_pesan_jumlah=None,
    gading_pesan_harga=None,
    gading_pesan_subtotal=None,
    gading_subtotal=0,
    gading_diskon=0,
    gading_voucher=0,
    gading_admin=0,
    gading_total=0
):

    if gading_nail_fahri_mode == "simpan":
        # Tahap 1 — Gading Siliwangi: mencetak struk di terminal
        print("\nSTRUK TRANSAKSI WARKOP WALIKOTA")
        print("Pelanggan : " + gading_nama)
        print("\nDetail Pesanan:")
        if gading_pesan_nama is not None:
            for gading_i in range(len(gading_pesan_nama)):
                print(
                    "  "
                    + gading_pesan_nama[gading_i]
                    + " x"
                    + str(gading_pesan_jumlah[gading_i])
                    + " (Rp "
                    + str(gading_pesan_harga[gading_i])
                    + ") = Rp "
                    + str(gading_pesan_subtotal[gading_i])
                )

        print("\nSubtotal                  : Rp " + str(gading_subtotal))
        if gading_diskon > 0:
            print("Diskon Minuman Dingin 15% : -Rp " + str(gading_diskon))
        else:
            print("Diskon Minuman Dingin 15% : Rp 0")
        if gading_voucher > 0:
            print("Potongan Voucher          : -Rp " + str(gading_voucher))
        else:
            print("Potongan Voucher          : Rp 0")
        print("Biaya Admin               : Rp " + str(gading_admin))
        print("Total Bayar               : Rp " + str(gading_total))
        print("Terima kasih telah berkunjung ke Warkop Walikota.")
        
        # Tahap 2 — Nail Al Gifari: menyimpan riwayat transaksi dan mengembalikan total bayar
        nail_nama_file = "laporan_warkop_walikota.txt"
        nail_nama_bersih = (
            gading_nama.strip().replace("|", " ").replace("\n", " ").replace("\r", " ")
        )
        nail_baris_simpan = (
            nail_nama_bersih
            + "|"
            + str(gading_subtotal)
            + "|"
            + str(gading_diskon)
            + "|"
            + str(gading_voucher)
            + "|"
            + str(gading_admin)
            + "|"
            + str(gading_total)
            + "\n"
        )
        nail_file = open(nail_nama_file, "a")
        nail_file.write(nail_baris_simpan)
        nail_file.close()
        print("Riwayat transaksi tersimpan ke " + nail_nama_file)
        nail_total_bayar = gading_total
        return nail_total_bayar

    elif gading_nail_fahri_mode == "rekap":
        # Tahap 3 — Moh. Fahri: membaca ulang laporan harian dan menampilkan rekap
        fahri_nama_file = "laporan_warkop_walikota.txt"
        fahri_file = open(fahri_nama_file, "r")
        fahri_daftar_baris = fahri_file.readlines()
        fahri_file.close()

        fahri_jumlah_transaksi = 0
        fahri_total_pendapatan = 0
        fahri_total_diskon = 0
        fahri_total_voucher = 0
        fahri_total_admin = 0

        print("\nREKAP LAPORAN HARIAN WARKOP WALIKOTA")
        print("\nRiwayat Transaksi:")
        for fahri_baris in fahri_daftar_baris:
            fahri_baris = fahri_baris.strip()
            if fahri_baris == "":
                continue
            fahri_kolom = fahri_baris.split("|")
            if len(fahri_kolom) != 6:
                continue
            if (
                not fahri_kolom[1].isdigit()
                or not fahri_kolom[2].isdigit()
                or not fahri_kolom[3].isdigit()
                or not fahri_kolom[4].isdigit()
                or not fahri_kolom[5].isdigit()
            ):
                continue

            fahri_nama_trx = fahri_kolom[0]
            fahri_sub_trx = int(fahri_kolom[1])
            fahri_diskon_trx = int(fahri_kolom[2])
            fahri_voucher_trx = int(fahri_kolom[3])
            fahri_admin_trx = int(fahri_kolom[4])
            fahri_total_trx = int(fahri_kolom[5])

            fahri_jumlah_transaksi = fahri_jumlah_transaksi + 1
            fahri_total_pendapatan = fahri_total_pendapatan + fahri_total_trx
            fahri_total_diskon = fahri_total_diskon + fahri_diskon_trx
            fahri_total_voucher = fahri_total_voucher + fahri_voucher_trx
            fahri_total_admin = fahri_total_admin + fahri_admin_trx

            print(
                "  "
                + str(fahri_jumlah_transaksi)
                + ". "
                + fahri_nama_trx
                + " | Subtotal: Rp "
                + str(fahri_sub_trx)
                + " | Diskon: Rp "
                + str(fahri_diskon_trx)
                + " | Voucher: Rp "
                + str(fahri_voucher_trx)
                + " | Admin: Rp "
                + str(fahri_admin_trx)
                + " | Total: Rp "
                + str(fahri_total_trx)
            )

        if fahri_jumlah_transaksi == 0:
            print("  Belum ada data transaksi valid di dalam file laporan.")
        else:
            print("\nRingkasan Harian:")
            print("  Total Transaksi         : " + str(fahri_jumlah_transaksi))
            print("  Total Diskon Diberikan  : Rp " + str(fahri_total_diskon))
            print("  Total Potongan Voucher  : Rp " + str(fahri_total_voucher))
            print("  Total Biaya Admin       : Rp " + str(fahri_total_admin))
            print("  Total Pendapatan Harian : Rp " + str(fahri_total_pendapatan))

# Program Utama
ada_transaksi = False
shift_berjalan = True

print("Sistem Kasir Warkop Walikota (Kelompok 5)")

while shift_berjalan:
    print("\nMenu Utama:")
    print("  1. Layani Pelanggan Baru")
    print("  2. TUTUP KASIR & Rekap Laporan Harian")
    pilihan_menu = input("Pilih menu (1/2): ").strip()

    if pilihan_menu == "1":
        nama_pelanggan = ""
        while nama_pelanggan == "":
            nama_pelanggan = input("\nMasukkan nama pelanggan: ").strip()
            if nama_pelanggan == "":
                print("Nama pelanggan tidak boleh kosong.")

        (
            subtotal_pesan,
            total_minuman_pesan,
            jumlah_minuman_pesan,
            daftar_nama_pesan,
            daftar_jumlah_pesan,
            daftar_harga_pesan,
            daftar_subtotal_pesan
        ) = gading_proses_pesanan()

        if len(daftar_nama_pesan) == 0:
            print("Tidak ada pesanan yang dikonfirmasi. Kembali ke menu utama.")
            continue

        kode_voucher = input("\nMasukkan kode voucher (kosongkan jika tidak ada): ").strip()
        voucher_valid = False
        if kode_voucher != "":
            voucher_valid = fahri_cek_voucher(kode_voucher, nama_pelanggan)
            if voucher_valid:
                print("Voucher valid! Potongan Rp 5000 diterapkan.")
            else:
                print("Kode voucher tidak valid. Potongan tidak diterapkan.")

        diskon_akhir, voucher_akhir, admin_akhir, total_akhir = nail_hitung_diskon_biaya(
            subtotal_pesan,
            total_minuman_pesan,
            jumlah_minuman_pesan,
            voucher_valid
        )

        total_tersimpan = gading_nail_fahri_laporan_harian(
            "simpan",
            nama_pelanggan,
            daftar_nama_pesan,
            daftar_jumlah_pesan,
            daftar_harga_pesan,
            daftar_subtotal_pesan,
            subtotal_pesan,
            diskon_akhir,
            voucher_akhir,
            admin_akhir,
            total_akhir
        )
        ada_transaksi = True

    elif pilihan_menu == "2":
        if ada_transaksi:
            gading_nail_fahri_laporan_harian("rekap")
        else:
            print("\nBelum ada transaksi pada shift ini.")
        print("\nKasir ditutup. Terima kasih telah bertugas.")
        shift_berjalan = False

    else:
        print("Pilihan tidak valid. Silakan masukkan 1 atau 2.")


        
