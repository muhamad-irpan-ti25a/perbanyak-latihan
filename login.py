batas = 3

while batas > 0:
    username = input("masukkan username :")
    password = input("masukkan password :")

    if username == "admin" and password == "123":
        print("login berhasil")      
    else:
        batas -= 1
        print("Username atau password salah")
        print("login gagal, percobaan tersisa:", batas)
        break
if batas == 0:
    print("akun terkunci")