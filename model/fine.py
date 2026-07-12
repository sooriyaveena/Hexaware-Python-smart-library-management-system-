class Fine:

    FINE_RATE_PER_DAY = 5.0

    def __init__(self,fine_id=None,issue_id=None,member_id=None,amount=0.0,is_paid=False,created_at=None):
        self.fine_id = fine_id
        self.issue_id = issue_id
        self.member_id = member_id
        self.amount = amount
        self.is_paid = is_paid
        self.created_at = created_at

    def __str__(self): # this is similar to toString in Java
        status = "Paid" if self.is_paid else "Pending"
        return f"Fine ID: {self.fine_id}, Amount: Rs.{self.amount:.2f}, Status: {status}"

    def __repr__(self):
        return f"Fine(fine_id={self.fine_id}, amount={self.amount}, is_paid={self.is_paid})"

    def mark_as_paid(self):
        self.is_paid = True

    def validate(self):
        errors = []

        if self.amount < 0:
            errors.append("Fine amount cannot be negative")

        if self.issue_id is None:
            errors.append("Issue ID is required")

        if self.member_id is None:
            errors.append("Member ID is required")

        return errors
    
    def to_dict(self):
        return {
        "fine_id": self.fine_id,
        "issue_id": self.issue_id,
        "member_id": self.member_id,
        "amount": self.amount,
        "is_paid": self.is_paid,
        "created_at": self.created_at
    }