
import bcrypt
import re

from database import register_user, get_user


def hash_password(password):
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def verify_password(password, hashed_password):
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )


def signup(username, email, password):
    if not username or not email or not password:
        return False, "Please fill all fields."

    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        return False, "Enter a valid email."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    if len(password.encode("utf-8")) > 72:
        return False, "Password is too long."

    hashed = hash_password(password)

    if register_user(username, email, hashed):
        return True, "Account created successfully!"

    return False, "Username or email already exists."



def login(email, password):
    user = get_user(email)

    if user and verify_password(password, user[3]):
        return True, {
            "id": user[0],
            "username": user[1]
        }

    return False, "Invalid email or password."
