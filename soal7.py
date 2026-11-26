menu = input("masukkan menu (1-4): ")

match menu:
    case "1":
        print("Es Teh|5.000")
    case "2":
        print("Es Jeruk|4.000")
    case "3":
        print("Kopi|8.000")
    case "4":
        print("Susu|6.000")
    case _:
        print("Menu tidak tersedia")