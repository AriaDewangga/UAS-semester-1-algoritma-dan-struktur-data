def hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja):
    total_gaji = 0
    jam_normal = 8

    for i in range(hari_kerja):
        if jam_kerja_per_hari <= jam_normal:
            gaji_harian = jam_kerja_per_hari * tarif_per_jam
        else:
            jam_lembur = jam_kerja_per_hari - jam_normal
            gaji_harian = (jam_normal * tarif_per_jam) + (jam_lembur * 1.5 * tarif_per_jam)

        total_gaji += gaji_harian

    return total_gaji


# Input dari pengguna
tarif_per_jam = int(input("Masukkan tarif gaji per jam: "))
jam_kerja_per_hari = int(input("Masukkan jam kerja per hari: "))
hari_kerja = int(input("Masukkan jumlah hari kerja dalam sebulan: "))

# Hitung dan cetak gaji bulanan
total = hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja)
print("Total gaji bulanan adalah:", total)