# Library Management System - Login Module

def login():
    print("===== Library Login =====")

    username = input("Enter username: ")
    password = input("Enter password: ")

    # Default credentials (for demo purpose)
    correct_username = "admin"
    correct_password = "1234"

    if username == correct_username and password == correct_password:
        print("Login Successful!")
        return True
    else:
        print("Login Failed! Invalid credentials.")
        return False


def main():
    print("Welcome to Library Management System")

    result = login()

    if result:
        print("Access granted to library system.")
    else:
        print("Access denied. Try again.")


main()
