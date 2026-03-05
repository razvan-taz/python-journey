count = 0

while count < 10:
    count += 1

    if count == 3:
        continue  # skip printing 3

    if count == 7:
        break     # stop the loop entirely

    print(count)

print("Loop ended")