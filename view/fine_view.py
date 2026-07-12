class FineView:

    @staticmethod
    def display_fine_menu():
        print("\n===== FINE MANAGEMENT =====")
        print("1. Calculate Fine")
        print("2. Pay Fine")
        print("3. View Fine By Member")
    @staticmethod
    def get_issue_id():
        return int(input("Enter Issue ID: "))

    @staticmethod
    def get_fine_id():
        while True:
            try:
                return int(input("Enter Fine ID: "))
            except ValueError:
                print("Fine ID must be a valid integer.")

    @staticmethod
    def get_issue_id():
        while True:
            try:
                return int(input("Enter Issue ID: "))
            except ValueError:
                print("Issue ID must be a valid integer.")

    @staticmethod
    def get_member_id():
        while True:
            try:
                return int(input("Enter Member ID: "))
            except ValueError:
                print("Member ID must be a valid integer.")

    @staticmethod
    def display_fine(fine):
        print(fine)

    @staticmethod
    def display_fine_amount(amount):
        print(f"Fine Amount: Rs.{amount}")

    @staticmethod
    def display_message(message):
        print(message)

    @staticmethod
    def display_member_fines(fines):
        print("\nMy Fine Details")
        print("-" * 40)
        if not fines:
            print("No Fine Records Found.")
            return
        for fine in fines:
            print(f"Fine ID   : {fine.fine_id}")
            print(f"Issue ID  : {fine.issue_id}")
            print(f"Amount    : ₹{fine.amount}")
            print(f"Paid      : {'Yes' if fine.is_paid else 'No'}")
            print("-" * 40)