import data

def view_history():

    print("\n===============================")
    print("        AQUAPOND REPORT")
    print("===============================")

    print(f"\nUser: {data.current_user}")

    logs = [l for l in data.buyer_logs if l["user"] == data.current_user]

    if not logs:
        print("\nNo records\n")
        return

    current = None
    subtotal = 0
    total = 0

    for log in logs:

        if current != log["buyer"]:
            if current:
                print(f"\nSubtotal: ₱{subtotal}\n")

            current = log["buyer"]
            subtotal = 0

            print("\n-----------------------")
            print(f"Buyer: {current}")
            print("-----------------------")

        print(f"{log['batch']} - {log['kg']}kg x {log['price']} = ₱{log['total']}")

        subtotal += log["total"]
        total += log["total"]

    print(f"\nSubtotal: ₱{subtotal}")

    print("\n===============================")
    print(f"TOTAL INCOME: ₱{total}")
    print("===============================\n")

    input("Press Enter to go back...")