class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0  # <--- Tugas: Tambah atribut ini

    def set_number_served(self, number):
        """Mengatur jumlah pelanggan sesuai angka yang diberikan."""
        self.number_served = number

    def increment_number_served(self, additional_customers):
        """Menambahkan jumlah pelanggan yang diberikan ke total saat ini."""
        self.number_served += additional_customers

# --- Praktik Penggunaannya ---
restaurant = Restaurant("RM Sederhana", "Masakan Padang")

# 1. Cetak awal
print(f"Jumlah awal: {restaurant.number_served}")

# 2. Ubah manual
restaurant.number_served = 10
print(f"Setelah diubah manual: {restaurant.number_served}")

# 3. Pakai set_number_served
restaurant.set_number_served(25)
print(f"Setelah set_number_served: {restaurant.number_served}")

# 4. Pakai increment_number_served
restaurant.increment_number_served(15) # Nambah 15 dari 25 tadi
print(f"Setelah increment (total harian): {restaurant.number_served}")