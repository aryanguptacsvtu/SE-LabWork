import re

class UserManager:
    def __init__(self):
        self.users = {}

    def register_user(self, username: str, email: str, password: str) -> dict:
        if username in self.users:
            raise ValueError("Username already exists.")
        
        if not self._is_valid_email(email):
            raise ValueError("Invalid email format.")
            
        if len(password) < 8:
            raise ValueError("Password must be at least 8 characters long.")

        user = {
            "username": username,
            "email": email,
            "status": "active"
        }
        self.users[username] = user
        return user

    def _is_valid_email(self, email: str) -> bool:
        email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        return bool(re.match(email_regex, email))