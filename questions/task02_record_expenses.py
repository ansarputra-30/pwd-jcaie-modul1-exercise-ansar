"""
=========================================
Task 2 - Record Expenses
=========================================

Create a program that asks the user to enter
5 expenses.

Each expense consists of:

- Category
- Amount

Store all expenses inside a list of dictionaries.

Example:

expenses = [
    {
        "category": "Food and Beverage",
        "amount": 50000
    }
]
"""

# Write your solution below


# Membuat list kosong untuk menyimpan semua pengeluaran
expenses = []

# Melakukan perulangan sebanyak 5 kali
for i in range(5):

    print("\nPengeluaran ke-", i + 1)

    # Meminta pengguna memasukkan kategori pengeluaran
    category = input("Masukkan kategori: ")

    # Meminta pengguna memasukkan jumlah pengeluaran
    amount = int(input("Masukkan jumlah pengeluaran: "))

    # Membuat dictionary untuk menyimpan kategori dan jumlah
    expense = {
        "category": category,
        "amount": amount
    }

    # Menambahkan dictionary ke dalam list expenses
    expenses.append(expense)

# Menampilkan semua data pengeluaran
print("\nDaftar Pengeluaran:")

for expense in expenses:
    print("Kategori:", expense["category"])
    print("Jumlah:", expense["amount"])
