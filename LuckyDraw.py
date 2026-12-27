import random

def number_game():
    global lucky_no
    lucky_no = random.randint(1 , 10)
    print("Guess any number from 1 to 10")
    global guess_no
    guess_no = int(input("Your Guess : "))
    if guess_no == lucky_no:
        print("Wooh ! You guessed it correct !!!")
    else:
        print("Oops ! Better luck next time...")


def coin_toss():
    global toss
    toss = random.choice(["heads" ,"tails"])
    print("The coin is in the air... make your guess noww !!! ")
    global guess
    guess = input("Heads or Tails ??? : ").lower()
    if guess == toss:
        print("Youu won the toss !! Your dream will come true....")
    else:
        print("Oops , you have to make your dream come true by yourself...")

print("Welcome to the Lucky Draw Game !!!!")
print()
answer = input("Do you want to start the game...???(Yes/No) : ").lower()
print("You have 3 chances for each game... All the best !!!")
print()
if answer == "yes" : 
    for i in range(3):
        number_game()
    print()
    print()
    for i in range(3):
        coin_toss()
else: 
    print("As you wish...")