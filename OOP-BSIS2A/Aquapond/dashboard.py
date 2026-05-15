import data

def show_dashboard():

    total_exp = sum(e["amount"] for e in data.expenses if e["user"] == data.current_user)
    total_inc = sum(l["total"] for l in data.buyer_logs if l["user"] == data.current_user)
    total_sold = sum(l["kg"] for l in data.buyer_logs if l["user"] == data.current_user)

    profit = total_inc - total_exp

    print("\n===== DASHBOARD =====")
    print(f"Expenses: ₱{total_exp}")
    print(f"Income: ₱{total_inc}")
    print(f"Profit: ₱{profit}")
    print(f"Sold: {total_sold} kg")
    print("=====================\n")