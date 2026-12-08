"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

# 1. Function untuk menampilkan semua pengeluaran
def show_expenses(expenses):
    print("No  Category                  Amount")

    nomor = 1

    for expense in expenses:
        print(f"{nomor:<4}{expense['category']:<26}{expense['amount']}")
        nomor += 1


# 2. Function untuk menghitung total pengeluaran
def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# 3. Function untuk mencari pengeluaran tertinggi
def highest_expense(expenses):
    highest = expenses[0]

    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense

    return highest


# Memanggil semua function

print("=== ALL EXPENSES ===")
show_expenses(expenses)

print("\n=== TOTAL EXPENSE ===")
total = calculate_total(expenses)
print(f"Total Expense: Rp{total}")

print("\n=== HIGHEST EXPENSE ===")
highest = highest_expense(expenses)
print(f"Category : {highest['category']}")
print(f"Amount   : Rp{highest['amount']}")
