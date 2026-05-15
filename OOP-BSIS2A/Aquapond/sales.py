import data

def get_batch(choice):
    if choice == "1":
        return "Primera"
    elif choice == "2":
        return "Segunda"
    elif choice == "3":
        return "Trisera"
    return None


def sales_menu():

    while True:
        print("\n=== HARVEST SALES ===")

        logs = [l for l in data.buyer_logs if l["user"] == data.current_user]

        total = 0

        if logs:
            for i, log in enumerate(logs):
                print(f"{i+1}. {log['buyer']} | {log['batch']} | {log['kg']}kg = ₱{log['total']}")
                total += log["total"]
        else:
            print("No sales yet")

        print(f"\nTotal Income: ₱{total}")

        print("\n1. Add Sale")
        print("2. Edit Sale")
        print("3. Delete Sale")
        print("4. Back")

        choice = input("Choose: ")

        # ➕ ADD SALE WITH PREVIEW
        if choice == "1":

            buyer = input("Buyer Name: ")

            while True:

                print("\nSelect Batch:")
                print("1. Primera")
                print("2. Segunda")
                print("3. Trisera")
                print("4. Finish")

                batch_choice = input("Choose: ")

                if batch_choice == "4":
                    break

                batch = get_batch(batch_choice)

                if not batch:
                    print("Invalid choice")
                    continue

                try:
                    price = float(input("Price: "))
                    kg = float(input("KG: "))
                except:
                    print("Invalid input")
                    continue

                total_sale = price * kg

                # 🔥 PREVIEW
                print(f"\n👉 {kg}kg x ₱{price} = ₱{total_sale}")

                confirm = input("Save this? (y/n): ").lower()

                if confirm == "y":
                    data.buyer_logs.append({
                        "user": data.current_user,
                        "buyer": buyer,
                        "batch": batch,
                        "kg": kg,
                        "price": price,
                        "total": total_sale
                    })

                    print(f"✔️ {batch} saved")
                else:
                    print("❌ Cancelled")

        # ✏️ EDIT
        elif choice == "2":

            index = int(input("Select number: ")) - 1

            if 0 <= index < len(logs):

                print("\nChange Batch:")
                print("1. Primera")
                print("2. Segunda")
                print("3. Trisera")

                new_batch = get_batch(input("Choose: "))

                try:
                    new_kg = float(input("New KG: "))
                    new_price = float(input("New Price: "))
                except:
                    print("Invalid input")
                    continue

                logs[index]["batch"] = new_batch if new_batch else logs[index]["batch"]
                logs[index]["kg"] = new_kg
                logs[index]["price"] = new_price
                logs[index]["total"] = new_kg * new_price

                print(f"👉 Updated: {new_kg}kg x ₱{new_price} = ₱{logs[index]['total']}")
                print("✅ Updated")

            else:
                print("Invalid selection")

        # 🗑️ DELETE
        elif choice == "3":

            index = int(input("Select number: ")) - 1

            if 0 <= index < len(logs):
                confirm = input("Delete this record? (y/n): ").lower()

                if confirm == "y":
                    data.buyer_logs.remove(logs[index])
                    print("🗑️ Deleted")
                else:
                    print("Cancelled")
            else:
                print("Invalid selection")

        # 🔙 BACK
        elif choice == "4":
            return

        else:
            print("Invalid choice")