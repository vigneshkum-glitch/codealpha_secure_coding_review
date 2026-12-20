import sqlite3
import hashlib
import secrets
import hmac
import getpass

DATABASE = "users.db"


# Create database
def create_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Hash password securely
def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        200000
    ).hex()


# Register new user
def register_user():
    username = input("Create username: ").strip()

    password = getpass.getpass("Create password: ")

    if not username or len(password) < 8:
        print("Username required and password must be at least 8 characters.")
        return

    salt = secrets.token_hex(16)

    password_hash = hash_password(password, salt)

    connection = sqlite3.connect(DATABASE)

    try:
        connection.execute(
            "INSERT INTO users VALUES (?, ?, ?)",
            (username, salt, password_hash)
        )

        connection.commit()
        print("Registration successful!")

    except sqlite3.IntegrityError:
        print("Username already exists.")

    finally:
        connection.close()


# Login user
def login_user():
    username = input("Enter username: ").strip()

    password = getpass.getpass("Enter password: ")

    connection = sqlite3.connect(DATABASE)

    user = connection.execute(
        "SELECT salt, password_hash FROM users WHERE username = ?",
        (username,)
    ).fetchone()

    connection.close()

    if user:
        salt, stored_hash = user

        entered_hash = hash_password(password, salt)

        if hmac.compare_digest(entered_hash, stored_hash):
            print("Login successful!")
            return

    print("Invalid username or password.")


# Main menu
def main():
    create_database()

    while True:
        print("\n===== SECURE LOGIN SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Select option: ")

        if choice == "1":
            register_user()

        elif choice == "2":
            login_user()

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()