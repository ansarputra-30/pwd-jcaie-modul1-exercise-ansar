"""
=========================================
Task 8 - Save Expenses to File
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Save all expenses into the following file:

data/expenses.txt

One expense per line.

Example file content:

Food and Beverage,50000
Transportation,20000
Entertainment,100000

After saving the data, display:

Expenses successfully saved.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

# Membuka file untuk menyimpan data
with open("data/expenses.txt", "w", encoding="utf-8") as file:

    # Mengulang setiap data pengeluaran
    for expense in expenses:

        # Menyimpan kategori dan jumlah pengeluaran
        file.write(f"{expense['category']},{expense['amount']}\n")

# Menampilkan pesan jika data berhasil disimpan
print("Expenses successfully saved.")
