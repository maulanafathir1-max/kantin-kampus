def hitung_diskon(total):
    if total >= 50000:
        return int(total * 10 / 100)
    elif total >= 30000:
        return int(total * 5 / 100)
    else:
        return 0

def total_bayar(total, diskon):
    return total - diskon

if __name__ == "__main__":
    print(hitung_diskon(60000))
    print(hitung_diskon(50000))
    print(hitung_diskon(40000))
    print(hitung_diskon(20000))
    print(total_bayar(60000, 6000))
