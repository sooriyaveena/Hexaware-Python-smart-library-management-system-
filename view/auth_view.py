class AuthView:

    @staticmethod
    def display_login_header():
        print("\n" + "=" * 40)
        print("SMART LIBRARY MANAGEMENT SYSTEM")
        print("=" * 40)

    @staticmethod
    def get_login_credentials():
        username = input("Enter Username (or type 'exit' to close the application): ")
        if username.lower() == "exit":
            return None, None
        password = input("Enter Password: ")
        return username, password

    @staticmethod
    def display_login_success(username):
        print(f"\nWelcome {username}")
        print("Login Successful")

    @staticmethod
    def display_login_failed():
        return

    @staticmethod
    def display_logout_message():
        print("Logged Out Successfully")