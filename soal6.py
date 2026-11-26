nama_bulan = input("masukkan nama bulan (1-6): ")

match nama_bulan:
    case "1":
        print("Januari")
    case "2":   
        print("Februari")
    case "3":
        print("Maret")  
    case "4":
        print("April")  
    case "5":
        print("Mei")
    case "6":
        print("Juni")
    case _:
        print("bulan tidak tersedia")