# login_app.py

user = {
    "username": "ahmed",
    "pass": "12345678",
    "name": "Ahmed Fuad",
    "age": 21,
    "mail": "ahmed@mail.ru",
}

MAX_ATTEMPTS = 3

def login_flow():
    attempts = 0
    locked = False
    print("=== Simple Login System ===")

    while attempts < MAX_ATTEMPTS and not locked:
        inp_user = input("Username: ").strip()
        inp_pass = input("Password: ").strip()

        if inp_user == user.get("username") and inp_pass == user.get("pass"):
            print(f"\n✅ Login successful! Welcome, {user.get('name')}.\n")
            print("Account information:")
            for k, v in user.items():
                print(f"  {k}: {v}")
            return
        else:
            attempts += 1
            remaining = MAX_ATTEMPTS - attempts
            print(f"❌ Incorrect credentials. {remaining} attempt(s) remaining.\n")

            if attempts >= MAX_ATTEMPTS:
                user.clear()
                locked = True
                print("🔒 Too many failed attempts. Account locked and data deleted.")
                print("Dictionary is now:", user)
                return

if __name__ == "__main__":
    while True:
        login_flow()
        choice = input("\nDo you want to retry? (r to retry / q to quit): ").strip().lower()
        if choice != "r":
            print("Goodbye.")
            break
