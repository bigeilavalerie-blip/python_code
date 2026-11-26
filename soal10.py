usia = int(input("masukkan usia: "))
if usia >= 17:
    print("==genre film==")
    print("horor")
    print("komedi")
    print("keluarga")
    print("aksi")


    genre_film = input("pilih genre film: ")

    if genre_film == "horor":
        print("1. film horor indonesia")
        print("2. film horor luar negeri")
        pilihan = input("pilihan jenis: ")

        if pilihan == "1":
            print("film horor indonesia")
        else:
            print("film horor luar negeri")


    elif genre_film == "komedi":
        print("1. film komedi indonesia")
        print("2. film komedi luar negeri")
        pilihan = input("pilihan jenis: ")

        if pilihan == "1":
            print("film komedi indonesia")
        else:
            print("film komedi luar negeri")


    elif genre_film == "keluarga":
        print("1. film keluarga indonesia")
        print("2. film keluarga luar negeri")
        pilihan = input("pilihan jenis: ")

        if pilihan == "1":
            print("film keluarga indonesia")
        else:
            print("film keluarga luar negeri")


    elif genre_film == "aksi":
        print("1. film hollywood indonesia")
        print("2. film bollywood")
        pilihan = input("pilihan jenis: ")

    if pilihan == "1":
        print("film hollywood indonesia")
    else: 
        print("film bollywood")


else: 
    print("==genre film==")
    print("animasi 2 dimensi")
    print("animasi 3 dimensi")


    genre_film = input("pilih genre film: ")

    if genre_film == "animasi 2 dimensi":
        print("1. naruto")
        print("2. one piece")
        pilihan = input("pilihan jenis: ")

        if pilihan == "1":
            print("naruto")
        else:
            print("one piece")


    elif genre_film == "animasi 3 dimensi":
            print("1. nemo")
            print("2. kunfu panda")
            pilihan = input("pilihan jenis: ")
    
            if pilihan == "1":
                print("nemo")
            else:
                print("kunfu panda")

print("selamat menyaksikan!")