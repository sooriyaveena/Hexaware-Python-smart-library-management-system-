import re


class Member:

    def __init__(self, member_id=None,user_id=None, name=None, email=None,phone=None,address=None,registered_at=None):
        self.member_id = member_id
        self.user_id = user_id
        self.name = name
        self.email = email
        self.phone = phone
        self.address = address
        self.registered_at = registered_at

    def __str__(self):
        return (
            f"Member ID: {self.member_id}, "
            f"User ID: {self.user_id}, "
            f"Name: {self.name}, "
            f"Email: {self.email}"
        )

    def __repr__(self):
        return (
            f"Member(member_id={self.member_id}, "
            f"user_id={self.user_id}, "
            f"name='{self.name}', "
            f"email='{self.email}')"
        )

    def validate(self):
        errors = []
        name = (self.name or "").strip()
        email = (self.email or "").strip()
        phone = (self.phone or "").strip()
        address = (self.address or "").strip()

        if not re.fullmatch(r"[A-Za-z ]{2,50}", name):
            errors.append("Member name must contain 2 to 50 alphabetic characters.")
        if not re.fullmatch(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}",email):
            errors.append("Invalid email address.")
        if not re.fullmatch(r"[6-9]\d{9}", phone):
            errors.append("Phone number must contain exactly 10 digits and start with 6, 7, 8, or 9.")
        elif len(set(phone)) == 1:
            errors.append("Phone number cannot contain the same digit repeated.")
        if not address:
            errors.append("Address cannot be empty.")
        return errors

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "address": self.address,
            "registered_at": self.registered_at
        }