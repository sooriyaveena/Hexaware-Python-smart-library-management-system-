class UserView:

    @staticmethod
    def display_user_menu():
        print("\n===== USER MANAGEMENT =====")
        print("1. Add User")
        print("2. View User By ID")
        print("3. View User By Username")
        print("4. View All Users")
        print("5. Update User")
        print("6. Delete User")

    @staticmethod
    def get_user_details():
        username = input("Enter Username: ").strip()
        password = input("Enter Password: ").strip()
        role = input("Enter Role: ").strip().lower()
        return username, password, role

    @staticmethod
    def get_user_id():
        while True:
            try:
                return int( input("Enter User ID: "))
            except ValueError:
                print("User ID must be a number")

    @staticmethod
    def get_username():
        return input("Enter Username: ").strip()

    @staticmethod
    def display_user(user):
        print("\nUser Details")
        print("-" * 40)
        print(user)

    @staticmethod
    def display_users(users):
        if not users:
            print("No Users Found")
            return
        print("\nUser List")
        print("-" * 40)
        for user in users:
            print(user)
            
    @staticmethod
    def get_updated_user_details(user):
        print(f"Current Username: {user.username}")
        username = input("Enter New Username (Press Enter to keep current): ")
        password = input("Enter New Password (Press Enter to keep current): ")
        print(f"Current Role: {user.role}")
        role = input("Enter New Role (Press Enter to keep current): ")
        return (
            username if username else user.username,
            password if password else user.password,
            role if role else user.role
        )

    @staticmethod
    def display_message(message):
        print(message)