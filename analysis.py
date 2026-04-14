import pandas as pd
import json
import matplotlib.pyplot as plt
import matplotlib
from sklearn.linear_model import LinearRegression
from datetime import datetime, timedelta

matplotlib.use("TkAgg")

# load JSON
with open("data/transactions.json") as f:
    transactions = json.load(f)

# ubah ke format tabular
rows = []

for trx in transactions:
    date = trx.get("date", "unknown")

    for item in trx["items"]:
        rows.append(
            {
                "date": date,
                "product": item["name"],
                "qty": item["qty"],
                "subtotal": item["subtotal"],
            }
        )

df = pd.DataFrame(rows)
df = df[df["date"] != "unknown"]

print(df)
product_sales = df.groupby("product")["qty"].sum()

product_sales.plot(kind="bar")
plt.title("Penjualan per Produk")
plt.xlabel("Produk")
plt.ylabel("Jumlah Terjual")
plt.savefig("sales_chart.png")
print("Grafik disimpan sebagai sales_chart.png")
# ubah date ke angka (simple)
df["date_num"] = pd.to_datetime(df["date"]).map(lambda x: x.toordinal())

# fitur (X) dan target (y)
X = df[["date_num"]]
y = df["subtotal"]

model = LinearRegression()
model.fit(X, y)


tomorrow = datetime.now() + timedelta(days=1)
tomorrow_num = tomorrow.toordinal()

tomorrow_df = pd.DataFrame({"date_num": [tomorrow_num]})

prediction = model.predict(tomorrow_df)
print(f"\nPrediksi penjualan besok: Rp{int(prediction[0])}")
