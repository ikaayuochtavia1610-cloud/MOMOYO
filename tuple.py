# --- Contoh Kode Tuple ---

# 1. Membuat Tuple
data_server = ("192.168.1.1", 80, "admin", "admin")
print(f"Data server: {data_server}")


# 2. Mengambil data (sama seperti List)
print(f"IP Address: {data_server[0]}")


# 3. Menghitung data dengan .coumt()
print(f"Kata 'admin' muncul: {data_server.count('admin')} kali")


# 4. Mencari posisi dengan .indeks()
print(f"Port 80 ada indeks: {data_server.index(80)}")