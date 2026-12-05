from harga import nama_menu, harga_menu
from diskon import hitung_diskon, total_bayar
from pembayaran import hitung_kembalian, status_pembayaran


def tampilkan_menu():
    print("=== KASIR KANTIN KAMPUS ===")
    print("1. Nasi Goreng  - Rp15000")
    print("2. Mie Ayam     - Rp12000")
    print("3. Es Teh       - Rp5000")


def main():
    tampilkan_menu()

    kode = int(input("Pilih kode menu (1-3): "))
    jumlah = int(input("Masukkan jumlah beli: "))

    menu = nama_menu(kode)
    harga_satuan = harga_menu(kode)

    if harga_satuan == 0:
        print("Kode menu tidak valid!")
        return

    subtotal = harga_satuan * jumlah
    potongan = hitung_diskon(subtotal)
    tagihan = total_bayar(subtotal, potongan)

    print(f"\nPesanan : {menu} x{jumlah}")
    print(f"Subtotal: Rp{subtotal}")
    print(f"Diskon  : Rp{potongan}")
    print(f"Total   : Rp{tagihan}")

    uang = int(input("Masukkan uang bayar: Rp"))
    status = status_pembayaran(tagihan, uang)
    kembalian = hitung_kembalian(tagihan, uang)

    print(f"Status  : {status}")
    if kembalian >= 0:
        print(f"Kembali : Rp{kembalian}")


if __name__ == "__main__":
    main()
