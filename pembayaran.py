def hitung_kembalian(total_bayar, uang_bayar):
    if uang_bayar < total_bayar:
        return -1
    return uang_bayar - total_bayar

def status_pembayaran(total_bayar, uang_bayar):
    if uang_bayar < total_bayar:
        return "Uang kurang"
    elif uang_bayar == total_bayar:
        return "Lunas (Uang pas)"
    else:
        return "Lunas"

if __name__ == "__main__":
    print(hitung_kembalian(50000, 30000))
    print(status_pembayaran(50000, 30000))
    print(hitung_kembalian(50000, 50000))
    print(status_pembayaran(50000, 50000))
    print(hitung_kembalian(50000, 75000))
    print(status_pembayaran(50000, 75000))
