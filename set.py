# --- Contoh Kode Set ---
# 1. Membuat Set (Perhatian, ada data "futsal" dan "gaming" yang douuble)
hobi_budi = {"futsal", "gaming", "baca komik", "futsal", "gaming", "gaming"}

# Saat di-print, data yang double otomatis hilang
print(f"Hobi Budi (unnik): {hobi_budi}")


# 2. Menambah data dengan .add()
hobi_budi.add("koding")
hobi_budi.add("futsal") # Ini akan diabaikan karena "futsal" sudah ada
print(f"Setelah ditambah: {hobi_budi}")


# 3. menghapus data dengan .discard() (cara aman)
hobi_budi.discard("baca komik")
hobi_budi.discard("renang") #tidak error walaupun "renang" tidak ada
print(f"Setelah dihapus: {hobi_budi}")


# 4. Operasi HImpunan (Irisam & Gabungan)
hobi_ika = {"gaming", "masak", "koding"}

hobi_sama = hobi_budi.intersection(hobi_ika)
print(f"Hobi yang sama: {hobi_sama}")

hobi_gabungan = hobi_budi.union(hobi_ika)
print(f"Semmua hobi jika digabung: {hobi_gabungan}")