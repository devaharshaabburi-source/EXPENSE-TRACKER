import csv
from collections import defaultdict

FILE_NAME = "expenses.csv"

# Create file with headers if not exists
try:
    with open(FILE_NAME, "x", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Amount", "Category", "Description"])
except FileExistsError:
    pass


def add_expense():
    amount = input("Enter amount: ₹")
    category = input("Enter category (Food, Travel, Shopping, etc): ")
    description = input("Enter description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount, category, description])

    print("✅ Expense added successfully!\n")


def view_expenses():
    print("\n--- All Expenses ---")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            print(f"₹{row[0]} | {row[1]} | {row[2]}")

    print()


def total_expenses():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            total += float(row[0])

    print(f"\n💰 Total Expenses: ₹{total}\n")


def category_summary():
    categories = defaultdict(float)

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            categories[row[1]] += float(row[0])

    print("\n--- Category Summary ---")

    for category, amount in categories.items():
        print(f"{category}: ₹{amount}")

    print()


while True:
    print("====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Category Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        print("Exiting Expense Tracker...")
        break

    else:
        print("❌ Invalid choice. Try again.\n")