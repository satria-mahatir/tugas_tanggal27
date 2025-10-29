#perulangan 1-10
print("\n 1. Perulangan 'while' 1-10 ")
i = 1
while i <= 10:
    print('Perulangan ke-', i)
    i += 1
    
#hitung bilangan genap 1-50    
print("\n 2. perulangan for  menghitung bilangan genap 1-50")
total_genap = 0

for angka in range(2, 51, 2):
    total_genap += angka 
print("toal bilangan genap 1-50 adalah :", total_genap)


#menampilkan setiap huruf dari nama
print("\n 3. menampilkan setiap huruf dari nama")
nama = "tama"

for huruf in nama:
    print(huruf)
    
#mengulang yang di input sampe ketik selesai baru berhenti codenya    
print("\n 4. Input Berulang Sampai 'selesai' ")
print("Ketik 'selesai' untuk menghentikan program.")

while True:
    input_pengguna = input("Masukkan sesuatu: ")

    
    if input_pengguna.lower() == "selesai":
        print("Perulangan dihentikan.")
        break 
    else:
        print(f"Anda mengetik: {input_pengguna}")
        
        
# Program untuk menampilkan tabel perkalian 1x1 sampai 10x10
print("\n 5. Tabel Perkalian (1-10) ")
for i in range(1, 11):
    for j in range(1, 11):
        hasil = i * j
        print(f"{i} x {j} = {hasil}")

    print("-" * 10)
    
# Program untuk meminta input nama dan jumlah ulangan, lalu menampilkan ucapan berulang

print("\n 6. Program Ucapan Berulang ")

nama_siswa = input("Masukkan nama: ")

while True:
    try:
        jumlah_ulangan = int(input("Masukkan jumlah: "))
        if jumlah_ulangan >= 0:
            break
        else:
            print("Jumlah harus angka positif. Coba lagi.")
    except ValueError:
        print("Input tidak valid. Harap masukkan angka.")

print("\nOutput:")
for _ in range(jumlah_ulangan):
    print(f"Halo {nama_siswa}!")