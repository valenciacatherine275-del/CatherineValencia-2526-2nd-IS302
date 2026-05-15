import data

def expense_menu():

    while True:
        print("\n=== EXPENSES ===")

        user_exp = [e for e in data.expenses if e["user"] == data.current_user]

        total = 0

        if user_exp:
            for i, e in enumerate(user_exp):
                print(f"{i+1}. {e['name']} - ₱{e['amount']}")
                total += e["amount"]
        else:
            print("No expenses yet")

        print(f"\nTotal: ₱{total}")

        print("\n1. Add Expense")
        print("2. Edit Expense")
        print("3. Delete Expense")
        print("4. Back")

        choice = input("Choose: ")

        if choice == "1":
            name = input("Expense Name: ")
            amount = float(input("Amount: "))

            data.expenses.append({
                "user": data.current_user,
                "name": name,
                "amount": amount
            })

            print("✅ Added")

        elif choice == "2":
            index = int(input("Select number: ")) - 1

            if 0 <= index < len(user_exp):
                user_exp[index]["name"] = input("New Name: ")
                user_exp[index]["amount"] = float(input("New Amount: "))
                print("✅ Updated")
            else:
                print("Invalid")

        elif choice == "3":
            index = int(input("Select number: ")) - 1

            if 0 <= index < len(user_exp):
                data.expenses.remove(user_exp[index])
                print("🗑️ Deleted")
            else:
                print("Invalid")

        elif choice == "4":
            return