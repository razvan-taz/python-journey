correct_user = "razvan"
correct_pass = "python123"

user = input("Username: ")
password = input("Password: ")

user_ok = (user == correct_user)
pass_ok = (password == correct_pass)

if user_ok and pass_ok:
    print("Login successful.")
else:
    if not user_ok:
        print("Login failed: unknown username.")
    if not pass_ok:
        print("Login failed: incorrect password.")