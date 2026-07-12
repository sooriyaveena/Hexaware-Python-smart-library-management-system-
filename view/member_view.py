class MemberView:

    @staticmethod
    def display_member_menu():
        print("\n===== MEMBER MANAGEMENT =====")
        print("1. Add Member")
        print("2. View Member")
        print("3. View All Members")
        print("4. Update Member")
        print("5. Delete Member")

  
    @staticmethod
    def get_member_details():
        username = input("Enter Username: ")
        password = input("Enter Password: ")
        name = input("Enter Name: ")
        email = input("Enter Email: ")
        phone = input("Enter Phone Number: ")
        address = input("Enter Address: ")

        return (username,password,name,email,phone,address)

    @staticmethod
    def get_member_id():
        while True:
            try:
                return int(input("Enter Member ID: "))
            except ValueError:
                print("Member ID must be a valid integer.")

    @staticmethod
    def display_member(member):
        print("\nMember Details")
        print("-" * 40)
        print(f"Member ID : {member.member_id}")
        print(f"User ID   : {member.user_id}")
        print(f"Name      : {member.name}")
        print(f"Email     : {member.email}")
        print(f"Phone     : {member.phone}")
        print(f"Address   : {member.address}")

    @staticmethod
    def display_members(members):
        if not members:
            print("No Members Found")
            return
        print("\nMember List")
        print("-" * 40)
        for member in members:
            print(member)


    @staticmethod
    def get_updated_member_details(member):
        print(f"Current Name: {member.name}")
        name = input("Enter New Name (Press Enter to keep current): ")
        print(f"Current Email: {member.email}")
        email = input("Enter New Email (Press Enter to keep current): ")
        print(f"Current Phone: {member.phone}")
        phone = input("Enter New Phone (Press Enter to keep current): ")
        print(f"Current Address: {member.address}")
        address = input("Enter New Address (Press Enter to keep current): ")
        return (
            name if name else member.name,
            email if email else member.email,
            phone if phone else member.phone,
            address if address else member.address
        )

    @staticmethod
    def display_message(message):
        print(message)