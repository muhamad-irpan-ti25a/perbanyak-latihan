buah = ['apel', 'jeruk', 'mangga']

while = True:
    print("=== menu buah ===")
    print("1. Lihat daftar buah")
    print("2. tambah buah")
    print("3. hapus buah")
    print("4. cari buah")
    print("5. keluar")

    pilihan = int(input("masukkan nomor pilihan :"))

    if pilihan == 1:
        for index, daftar in enumerate(buah, start=1):
            print(index, daftar)
    elif pilihan == 2:
        nama = input("masukkan nama buah :").lower()
        if nama in buah:
            print("buah sudah ada")
        else:
            buah.append(nama)
            print("buah berhasil ditambahkan")
    elif pilihan == 3:
        nama = input("masukkan nama buah yang inin di remove :").lower()
        if nama in buah:
            buah.remove(nama)
            print("buah berhasil dihapus")
        else:
            print("buah tidak ditemukan")
    elif pilihan == 4:
        nama = input("masukkan nama buah yang ingin dicari")
        if nama in buah:
            index = buah.index(nama)
            print("buah ditemukan di index ke-", index)
        else:
            print("buah tidak ditemukan")

    elif pilihan == 5:
        print("terima kasih")
    break
else:
        print("Pilihan tidak valid!")
