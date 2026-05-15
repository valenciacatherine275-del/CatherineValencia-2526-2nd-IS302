import auth
import data
import dashboard
import expenses
import sales
import history

def main():

    while True:

        print("=== AQUAPOND SYSTEM ===")
        print("1. Login")
        print("2. Register")
        print("3. Forgot Password")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            if auth.login():
                dashboard_menu()

        elif choice == "2":
            auth.register()

        elif choice == "3":
            auth.forgot_password()

        elif choice == "4":
            break


def dashboard_menu():

    while True:

        dashboard.show_dashboard()

        print(f"👤 {data.current_user}")
        print("1. Expenses")
        print("2. Harvest Sales")
        print("3. Reports")
        print("4. Logout")

        choice = input("Choose: ")

        if choice == "1":
            expenses.expense_menu()

        elif choice == "2":
            sales.sales_menu()

        elif choice == "3":
            history.view_history()

        elif choice == "4":
            data.current_user = None
            break


main()