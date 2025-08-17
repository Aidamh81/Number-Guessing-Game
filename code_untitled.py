import random

print("بازی حدس عدد (۱ تا ۱۰۰)")
number = random.randint(1, 100)

while True:
    guess = int(input("حدس شما: "))
    if guess < number:
        print("عدد بزرگتر است.")
    elif guess > number:
        print("عدد کوچکتر است.")
    else:
        print("آفرین! درست حدس زدی 🎉")
        break