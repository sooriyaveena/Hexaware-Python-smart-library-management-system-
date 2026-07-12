class InvalidFineException(Exception):

    def __init__(self, message="Invalid fine"):
        self.message = message
        super().__init__(self.message)

    def get_error_details(self):
        return f"Error Details: {self.message}"

    def __str__(self):
        return self.message