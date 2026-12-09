"""
=========================================
Task 1 - Expense Category Validation
=========================================

Create a program that asks the user to enter
an expense category.

Valid categories:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

If the category is valid, display:

Category accepted.

Otherwise display:

Invalid category!
"""

# Write your solution below


# Meminta pengguna memasukkan kategori pengeluaran
category = input("Masukkan kategori pengeluaran: ")

# Mengecek apakah kategori yang dimasukkan valid
if category == "Food and Beverage":
    print("Category accepted.")

elif category == "Transportation":
    print("Category accepted.")

elif category == "Payment and Installation":
    print("Category accepted.")

elif category == "Entertainment":
    print("Category accepted.")

elif category == "Others":
    print("Category accepted.")

else:
    print("Invalid category!")
