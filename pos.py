import json
import os

PRODUCT_FILE = "data/products.json"
TRANSACTION_FILE = "data/transactions.json"


def load_data(file):
    if not os.path.exists(file):
        return []
    with open(file, "r") as f:
        return json.load(f)


def save_data(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)


def add_product():
    products = load_data(PRODUCT_FILE)

    name = input("Nama produk: ")
    price = int(input("Harga: "))

    product = {"id": len(products) + 1, "name": name, "price": price}

    products.append(product)
    save_data(PRODUCT_FILE, products)

    print("✅ Produk ditambahkan!")


def view_products():
    products = load_data(PRODUCT_FILE)

    if not products:
        print("Belum ada produk.")
        return

    print("\n=== DAFTAR PRODUK ===")
    for p in products:
        print(f"{p['id']}. {p['name']} - Rp{p['price']}")


def main():
    while True:
        print("\n=== POS MENU ===")
        print("1. Tambah Produk")
        print("2. Lihat Produk")
        print("3. Keluar")

        choice = input("Pilih menu: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            print("Bye!")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
