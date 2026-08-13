import random

def play_game(a,b):
    lucky_num = random.randint(a,b)

    print("!--- Guess The Lucky Number ---!")

    while True:
        user_num = int(input("Enter The Lucky Number : "))

        if user_num == lucky_num:
            print("You Won The Game")
            print("!--- Game Over ---!")
            print("!--- Thank You for Playing ---!")
            break

        elif user_num < lucky_num:
                print("Guess number is Too Low")
        else:
            print("Guess number is Too High")

print("!--- Game Start ---!")
a = int(input("Enter the 1st number : "))
b = int(input("Enter the 2nd number : "))

play_game(a,b)


        