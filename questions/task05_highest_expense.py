"""
=========================================
Task 5 - Highest Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Find the expense with the highest amount.

Expected output:

Highest Expense

Category : Entertainment
Amount   : Rp100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

# Menyimpan data pengeluaran tertinggi
highest_expense = expenses[0]

# Memeriksa setiap data pengeluaran
for expense in expenses:
    if expense["amount"] > highest_expense["amount"]:
        highest_expense = expense

# Menampilkan hasil pengeluaran tertinggi
print("Highest Expense")
print("Category :", highest_expense["category"])
print("Amount   : Rp" + str(highest_expense["amount"]))
