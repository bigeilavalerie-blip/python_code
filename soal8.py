pilihan = input("masukkan pilihan kategori (1. teori, 2. praktik): ")


match pilihan:
    case "1":
        nilai = int(input("masukkan nilai ujian: "))
        if nilai >= 75:
            print("selamat anda lulus")
        else:
            print("maaf anda belum lulus")
    case "2":
        nilai = int(input("masukkan nilai ujian: "))
        if nilai >= 75:
            print("selamat anda lulus") 
        else:
            print("maaf anda belum lulus")
    case _:
        print("kategori tidak tersedia")
