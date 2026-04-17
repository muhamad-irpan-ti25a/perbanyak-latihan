buah = ['apel', 'jeruk', 'mangga', 'pisang', 'anggur']

for fruits in buah:
    print(fruits)

for index, fruits in enumerate(buah, start=1):
    print(index, fruits)

cari = input("masukkan nama buah :").lower()

if cari in buah:
    index = buah.index(cari)
    print("Buah ditemukan di index ke-", index)
    print("nomor urut", index + 1)
else:
    print("Buah tidak ditemukan")