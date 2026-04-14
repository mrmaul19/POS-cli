import json
import os
from datetime import datetime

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


def create_transaction():
    products = load_data(PRODUCT_FILE)
    transactions = load_data(TRANSACTION_FILE)

    if not products:
        print("Produk kosong.")
        return

    view_products()

    cart = []
    total = 0

    while True:
        product_id = input("\nMasukkan ID produk (atau 'q' untuk selesai): ")

        if product_id.lower() == "q":
            break

        product = next((p for p in products if p["id"] == int(product_id)), None)

        if not product:
            print("❌ Produk tidak ditemukan!")
            continue

        qty = int(input("Jumlah: "))
        subtotal = product["price"] * qty
        total += subtotal

        cart.append({"name": product["name"], "qty": qty, "subtotal": subtotal})

        print(f"✔ Ditambahkan: {product['name']} x{qty}")

    if not cart:
        print("Tidak ada transaksi.")
        return

    transaction = {
        "items": cart,
        "total": total,
        "date": datetime.now().strftime("%Y-%m-%d"),
    }

    transactions.append(transaction)
    save_data(TRANSACTION_FILE, transactions)
    # ✅ PINDAHKAN KE SINI
    print("\n✅ Transaksi berhasil!")
    print(f"Total: Rp{total}")

    print("\n=== STRUK ===")
    for item in cart:
        print(f"{item['name']} x{item['qty']} = Rp{item['subtotal']}")
    print(f"TOTAL: Rp{total}")


from datetime import datetime


def sales_report():
    transactions = load_data(TRANSACTION_FILE)

    if not transactions:
        print("Belum ada transaksi.")
        return

    today = datetime.now().strftime("%Y-%m-%d")

    total_sales = 0
    total_transactions = 0
    product_summary = {}

    for trx in transactions:
        if trx.get("date") != today:
            continue

        total_sales += trx["total"]
        total_transactions += 1

        for item in trx["items"]:
            name = item["name"]
            qty = item["qty"]

            if name not in product_summary:
                product_summary[name] = 0

            product_summary[name] += qty

    print(f"\n=== LAPORAN HARI INI ({today}) ===")

    if total_transactions == 0:
        print("Belum ada transaksi hari ini.")
        return

    print(f"Total Transaksi: {total_transactions}")
    print(f"Total Penjualan: Rp{total_sales}")

    best_product = max(product_summary, key=product_summary.get)
    print(f"Produk Terlaris: {best_product}")

    print("\nDetail:")
    for name, qty in product_summary.items():
        print(f"{name}: {qty}")


def main():
    while True:
        print("\n=== POS MENU ===")
        print("1. Tambah Produk")
        print("2. Lihat Produk")
        print("3. Transaksi")
        print("4. Laporan Penjualan")
        print("5. Keluar")

        choice = input("Pilih menu: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            create_transaction()
        elif choice == "4":
            sales_report()
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
