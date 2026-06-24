import csv
import os

FILE_CSV = "barang.csv"


# =========================
# LINKED LIST
# =========================
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def tambah(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def tampilkan(self):
        current = self.head

        if current is None:
            print("\nData kosong!")
            return

        print("\n===== DATA BARANG =====")
        print(f"{'ID':<10}{'Nama':<20}{'Stok':<10}{'Harga':<15}")

        while current:
            barang = current.data
            print(
                f"{barang['id']:<10}"
                f"{barang['nama']:<20}"
                f"{barang['stok']:<10}"
                f"{barang['harga']:<15}"
            )
            current = current.next

    def hapus(self, id_barang):
        current = self.head
        prev = None

        while current:
            if current.data["id"] == id_barang:
                if prev is None:
                    self.head = current.next
                else:
                    prev.next = current.next
                return True

            prev = current
            current = current.next

        return False

    def update(self, id_barang, data_baru):
        current = self.head

        while current:
            if current.data["id"] == id_barang:
                current.data = data_baru
                return True

            current = current.next

        return False

    def to_list(self):
        data = []
        current = self.head

        while current:
            data.append(current.data)
            current = current.next

        return data


# =========================
# INVENTORY SYSTEM
# =========================
class Inventory:
    def __init__(self):
        self.linked_list = LinkedList()
        self.barang_dict = {}
        self.load_csv()

    # =========================
    # LOAD CSV
    # =========================
    def load_csv(self):
        if not os.path.exists(FILE_CSV):
            return

        with open(FILE_CSV, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                barang = {
                    "id": row["id"],
                    "nama": row["nama"],
                    "stok": int(row["stok"]),
                    "harga": int(row["harga"])
                }

                self.linked_list.tambah(barang)
                self.barang_dict[barang["id"]] = barang

    # =========================
    # SIMPAN CSV
    # =========================
    def simpan_csv(self):
        data = self.linked_list.to_list()

        with open(FILE_CSV, mode="w", newline="", encoding="utf-8") as file:
            fieldnames = ["id", "nama", "stok", "harga"]

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for barang in data:
                writer.writerow(barang)

    # =========================
    # CREATE
    # =========================
    def tambah_barang(self):
        print("\n=== Tambah Barang ===")

        id_barang = input("ID Barang : ")

        if id_barang in self.barang_dict:
            print("ID sudah ada!")
            return

        nama = input("Nama Barang : ")

        try:
            stok = int(input("Stok : "))
            harga = int(input("Harga : "))
        except ValueError:
            print("Stok dan harga harus berupa angka!")
            return

        barang = {
            "id": id_barang,
            "nama": nama,
            "stok": stok,
            "harga": harga
        }

        self.linked_list.tambah(barang)
        self.barang_dict[id_barang] = barang

        self.simpan_csv()

        print("Barang berhasil ditambahkan!")

    # =========================
    # READ
    # =========================
    def tampilkan_barang(self):
        print("\n Menampilkan data...")
        self.linked_list.tampilkan()

    # =========================
    # UPDATE
    # =========================
    def update_barang(self):
        print("\n=== Update Barang ===")

        id_barang = input("Masukkan ID Barang : ")

        if id_barang not in self.barang_dict:
            print("Barang tidak ditemukan!")
            return

        nama = input("Nama Baru : ")

        try:
            stok = int(input("Stok Baru : "))
            harga = int(input("Harga Baru : "))
        except ValueError:
            print("Stok dan harga harus berupa angka!")
            return

        data_baru = {
            "id": id_barang,
            "nama": nama,
            "stok": stok,
            "harga": harga
        }

        self.linked_list.update(id_barang, data_baru)
        self.barang_dict[id_barang] = data_baru

        self.simpan_csv()

        print("Data berhasil diupdate!")

    # =========================
    # DELETE
    # =========================
    def hapus_barang(self):
        print("\n=== Hapus Barang ===")

        id_barang = input("Masukkan ID Barang : ")

        if self.linked_list.hapus(id_barang):
            del self.barang_dict[id_barang]

            self.simpan_csv()

            print("Barang berhasil dihapus!")
        else:
            print("Barang tidak ditemukan!")

    # =========================
    # SEARCH
    # =========================
    def cari_barang(self):
        print("\n=== Cari Barang ===")

        id_barang = input("Masukkan ID Barang : ")

        if id_barang in self.barang_dict:
            barang = self.barang_dict[id_barang]

            print("\n===== DATA DITEMUKAN =====")
            print("ID    :", barang["id"])
            print("Nama  :", barang["nama"])
            print("Stok  :", barang["stok"])
            print("Harga :", barang["harga"])
        else:
            print("Barang tidak ditemukan!")

    # =========================
    # SORT NAMA
    # =========================
    def sort_nama(self):
        data = self.linked_list.to_list()

        n = len(data)

        for i in range(n):
            for j in range(0, n - i - 1):
                if data[j]["nama"].lower() > data[j + 1]["nama"].lower():
                    data[j], data[j + 1] = data[j + 1], data[j]

        print("\n===== DATA URUT NAMA =====")
        print(f"{'ID':<10}{'Nama':<20}{'Stok':<10}{'Harga':<15}")

        for barang in data:
            print(
                f"{barang['id']:<10}"
                f"{barang['nama']:<20}"
                f"{barang['stok']:<10}"
                f"{barang['harga']:<15}"
            )

    # =========================
    # SORT STOK
    # =========================
    def sort_stok(self):
        data = self.linked_list.to_list()

        n = len(data)

        for i in range(n):
            for j in range(0, n - i - 1):
                if data[j]["stok"] > data[j + 1]["stok"]:
                    data[j], data[j + 1] = data[j + 1], data[j]

        print("\n===== DATA URUT STOK =====")
        print(f"{'ID':<10}{'Nama':<20}{'Stok':<10}{'Harga':<15}")

        for barang in data:
            print(
                f"{barang['id']:<10}"
                f"{barang['nama']:<20}"
                f"{barang['stok']:<10}"
                f"{barang['harga']:<15}"
            )


# =========================
# MAIN PROGRAM
# =========================
def menu():
    sistem = Inventory()

    while True:
        print("\n")
        print("=" * 40)
        print("      SISTEM INVENTORI BARANG")
        print("=" * 40)
        print("1. Tambah Barang")
        print("2. Tampilkan Barang")
        print("3. Update Barang")
        print("4. Hapus Barang")
        print("5. Cari Barang")
        print("6. Urutkan Nama")
        print("7. Urutkan Stok")
        print("8. Keluar")

        pilihan = input("Pilih Menu : ")

        if pilihan == "1":
            sistem.tambah_barang()

        elif pilihan == "2":
            sistem.tampilkan_barang()

        elif pilihan == "3":
            sistem.update_barang()

        elif pilihan == "4":
            sistem.hapus_barang()

        elif pilihan == "5":
            sistem.cari_barang()

        elif pilihan == "6":
            sistem.sort_nama()

        elif pilihan == "7":
            sistem.sort_stok()

        elif pilihan == "8":
            print("Program selesai...")
            break

        else:
            print("Pilihan tidak valid!")


menu()