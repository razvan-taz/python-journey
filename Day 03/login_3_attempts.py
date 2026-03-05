correct_user = "razvan"
correct_pass = "python123"

attempts_left = 3

while attempts_left > 0:
    user = input("Username: ")
    password = input("Password: ")

    if user == correct_user and password == correct_pass:
        print("Login successful.")
        break

    attempts_left -= 1

    if attempts_left > 0:
        print(f"Login failed. Attempts left: {attempts_left}")
    else:
        print("Login failed. Account locked.")