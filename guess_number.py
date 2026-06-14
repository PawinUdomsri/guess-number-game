import random

answer = random.randint(1, 100)

while True:
    guess = int(input("ทายตัวเลข 1-100: "))

    if guess < answer:
        print("น้อยเกินไป")
    elif guess > answer:
        print("มากเกินไป")
    else:
        print("ถูกต้อง!")
        break