age = int(input("Age: "))
has_id = input("Has ID? ").strip().lower() in ("y", "yes")
is_banned = input("Banned? (y/n): ").strip().lower() in ("y", "yes")

if is_banned:
    print("DENIED: banned user")
elif age < 18 and has_id:
    print("DENIED: under 18 (ID doesn't help here)")
elif age >= 18 and not has_id:
    print("DENIED: adult but no ID")
else:
    print("GRANTED")