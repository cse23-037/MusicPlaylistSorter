import time

USERNAME = "user123"
PASSWORD = "Givemetheykey123"

MAX_ATTEMPTS = 3
LOCKOUT_TIME = 300

def verify_credentials(username, password):
    """
    Check whether the supplied username and password are correct.
    """
    return username == USERNAME and password == PASSWORD

def login():
    """
    Authenticate a user using the correct username and password.
    Lock access for five minutes after three failed attempts.
    """
    attempts = 0

    while True:
        username = input("Enter username: ")
        password = input("Enter password: ")

        if verify_credentials(username, password):
            print("Login successful! Welcome.")
            return True

        attempts += 1
        remaining = MAX_ATTEMPTS - attempts

        print(f"Incorrect username or password. Attempts remaining: {remaining}")

        if attempts == MAX_ATTEMPTS:
            print("Too many failed attempts. You are locked out for five minutes.")

            time.sleep(LOCKOUT_TIME)

            print("Lockout period ended. You may try logging in again.")
            attempts = 0