def nama_menu(kode):
    if kode == 1:
        return "Nasi Goreng"
    elif kode == 2:
        return "Mie Ayam"
    elif kode == 3:
        return "Es Teh"
    else:
        return "Tidak ada"

def harga_menu(kode):
    if kode == 1:
        return 15000
    elif kode == 2:
        return 12000
    elif kode == 3:
        return 5000
    else:
        return 0

if __name__ == "__main__":
    print(nama_menu(1), harga_menu(1))
    print(nama_menu(3), harga_menu(3))
    print(nama_menu(9), harga_menu(9))
