# 1. Membuat List 
mapel_rpl = ["Pemrograman Dasar", "Sistem Komputer", "Desain Grafis"]
kelas = ['X RPL 1', 'X RPL 2', 'X RPL 3', 10, 11, 12, True, False]
print(f"List awal: {mapel_rpl}")
print(f"kelas : {kelas}")


# 2. Mengambil data (indeks mulai dari 0)
print(f"Mapel pertama: {mapel_rpl[2]}")
print(f"Kelas: {kelas[1]}")


# 3. Mengubah data
mapel_rpl[1] = "Jaringan Dasar"
print(f"Setelah diubah: {mapel_rpl}")


# 4. menambah data (di akhir) dengan .append()
mapel_rpl.append("Basis Data")
print(f"Setelah ditambah: {mapel_rpl}")


# 5. Menghapus data dengan .remove()
mapel_rpl.remove("Desain Grafis")
print(f"Setelah dihapus: {mapel_rpl}")


# 6. Menghitung panjang dengan len()
print(f"Jumlah mapel sekarang: {len(mapel_rpl)}")


# 7. Membuat list angka acak
angka = [6,8,7,5,9,3,2,4,1,10,15,14,12,18,17,16,19,12,11,20]
print(f"angka acak sebelum di shorting: {angka}")
angka.sort()
print(f"angka acak setelah di shorting: {angka}")
