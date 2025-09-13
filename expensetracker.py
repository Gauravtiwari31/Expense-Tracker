import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

# Initialize file with headers if not exists
def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])

def add_expense():
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    category = input("Enter category (e.g. Food, Travel, Shopping): ")
    description = input("Enter description: ")
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount! Try again.")
        return

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])
    print("✅ Expense added successfully!\n")

def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.\n")
        return

    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        total = 0
        print("\n------ All Expenses ------")
        for row in reader:
            print(f"Date: {row[0]}, Category: {row[1]}, Desc: {row[2]}, Amount: ₹{row[3]}")
            total += float(row[3])
        print("--------------------------")
        print(f"Total Spent: ₹{total}\n")

def search_by_category():
    category = input("Enter category to search: ")
    found = False
    total = 0
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            if row[1].lower() == category.lower():
                print(f"Date: {row[0]}, Desc: {row[2]}, Amount: ₹{row[3]}")
                total += float(row[3])
                found = True
    if not found:
        print("No expenses found in this category.\n")
    else:
        print(f"Total in {category}: ₹{total}\n")

def delete_all_expenses():
    confirm = input("⚠️ Are you sure you want to delete all expenses? (y/n): ")
    if confirm.lower() == "y":
        os.remove(FILE_NAME)
        init_file()
        print("All expenses deleted.\n")
    else:
        print("Action cancelled.\n")

def menu():
    while True:
        print("====== Personal Expense Tracker ======")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search by Category")
        print("4. Delete All Expenses")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_by_category()
        elif choice == "4":
            delete_all_expenses()
        elif choice == "5":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    init_file()
    menu()
