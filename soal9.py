jenis_pelanggan = input("masukkan jenis pelanggan (1. Member, 2. Non member): ")

diskon = 0

match jenis_pelanggan:
    case "1":
        nominal_belanja = int(input("masukkan nominal: Rp. "))
        if nominal_belanja >= 100000:
            print("kamu mendapatkan diskon 10%")
            diskon = nominal_belanja * 0.10

            harga_akhir = nominal_belanja - diskon
            print(f"Total yang harus anda bayar {harga_akhir}")
        else:
            print("Diskon 0%")

    case "2":
        nominal_belanja = int(input("masukkan nominal: Rp. "))   
        if nominal_belanja >= 100000:
            print("kamu mendapatkan diskon 5%")
            diskon = nominal_belanja * 0.05
            
            harga =nominal_belanja - diskon
            
            print(f"Total yang harus anda bayar {harga}")
        else:
            print("Diskon 0%")
    case _:
        print("tidak tersedia")