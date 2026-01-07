# Definisi fungsi
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        return "Error: pembagian dengan nol tidak boleh"
    else:
        return a / b


# Menu pilihan
print("Pilih operasi:")
print("1. Penjumlahan")
print("2. Pengurangan")
print("3. Perkalian")
print("4. Pembagian")

pilihan = input("Masukkan pilihan (1/2/3/4): ")

# Input angka
a = float(input("Masukkan angka pertama: "))
b = float(input("Masukkan angka kedua: "))

# Proses sesuai pilihan
if pilihan == "1":
    hasil = tambah(a, b)
elif pilihan == "2":
    hasil = kurang(a, b)
elif pilihan == "3":
    hasil = kali(a, b)
elif pilihan == "4":
    hasil = bagi(a, b)
else:
    hasil = "Pilihan tidak valid"

# Output
print("Hasil:", hasil)