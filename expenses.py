# Expense Tracker System

def add_expense():
    try:
        category = input("Enter category (Food/Travel/etc): ")
        amount = float(input("Enter amount: "))   # May raise ValueError

        with open("expenses.txt", "a") as file:
            file.write(f"{category},{amount}\n")

        print("✅ Expense added successfully!\n")

    except ValueError:
        print("❌ Invalid amount! Please enter a number.\n")


def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            print("\n📄 All Expenses:")
            print("------------------------")
            for line in file:
                category, amount = line.strip().split(",")
                print(f"Category: {category} | Amount: ₹{amount}")
            print()

    except FileNotFoundError:
        print("❌ No expense file found! Please add expenses first.\n")


def calculate_total():
    total = 0
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                _, amount = line.strip().split(",")
                total += float(amount)

        print(f"\n💰 Total Expense: ₹{total}\n")

    except FileNotFoundError:
        print("❌ No expense file found! Please add expenses first.\n")


def category_count():
    counts = {}
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                category, _ = line.strip().split(",")
                if category in counts:
                    counts[category] += 1
                else:
                    counts[category] = 1

        print("\n📊 Category-wise Count:")
        for cat, count in counts.items():
            print(f"{cat}: {count}")
        print()

    except FileNotFoundError:
        print("❌ No expense file found! Please add expenses first.\n")


# ----------- MENU -----------
while True:
    print("====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Category Count")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        calculate_total()
    elif choice == "4":
        category_count()
    elif choice == "5":
        print("👋 Exiting program...")
        break
    else:
        print("❌ Invalid choice! Try again.\n")
