import re


class User:

    VALID_ROLES = {"admin", "librarian","member"}

    def __init__(self,user_id=None, username=None, password=None, role="admin", created_at=None):
        self.user_id = user_id
        self.username = username
        self.password = password
        self.role = role
        self.created_at = created_at

    def __str__(self):
        return (
            f"User ID: {self.user_id}, "
            f"Username: {self.username}, "
            f"Role: {self.role}"
        )

    def __repr__(self):
        return (
            f"User(user_id={self.user_id}, "
            f"username='{self.username}', "
            f"role='{self.role}')"
        )

    def validate(self):
        errors = []
        username = (self.username or "").strip()
        password = (self.password or "").strip()
        role = (self.role or "").strip().lower()
        if not re.fullmatch(r"[A-Za-z0-9_]{3,20}", username):
            errors.append("Username must contain 3 to 20 characters and use only letters, numbers, or underscore.")
        if not password:
            errors.append("Password cannot be empty.")
        elif len(password) < 6:
            errors.append("Password must contain at least 6 characters.")

        if role not in self.VALID_ROLES:
            errors.append("Role must be either admin , librarian or member.")
        return errors

    def has_role(self, role):
        return (
            self.role is not None
            and self.role.strip().lower() == role.lower()
        )

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "username": self.username,
            "role": self.role,
            "created_at": self.created_at
        }