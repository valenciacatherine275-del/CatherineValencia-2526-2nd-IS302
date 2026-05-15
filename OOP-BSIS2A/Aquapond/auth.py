import data

def register():
    print("\n=== REGISTER ===")
    username = input("Username: ")
    password = input("Password: ")

    data.users.append({
        "username": username,
        "password": password
    })

    print("✅ Registered successfully\n")


def login():
    print("\n=== LOGIN ===")
    username = input("Username: ")
    password = input("Password: ")

    for user in data.users:
        if user["username"] == username and user["password"] == password:
            data.current_user = username
            print("✅ Login successful\n")
            return True

    print("❌ Invalid login\n")
    return False


def forgot_password():
    print("\n=== FORGOT PASSWORD ===")
    username = input("Enter username: ")

    for user in data.users:
        if user["username"] == username:
            print(f"Your password is: {user['password']}")
            return

    print("User not found\n")