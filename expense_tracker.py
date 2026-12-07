
expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Choose an option(1-4): ")

    if choice == "1":
        name = input("Expense name: ")
        amount = float(input("Amount spent: "))

        expenses.append({"name": name, "amount": amount})
        print("Expense added successfully!")

    elif choice == "2":
        for expense in expenses:
            print(expense["name"], "- ₦", expense["amount"])

    elif choice == "3":
        total = sum(expense["amount"] for expense in expenses)
        print("Total expenses: ₦", total)

    elif choice == "4":
        print("Thank you for your patronage!")
        break

    else:
        print("Invalid option!")
