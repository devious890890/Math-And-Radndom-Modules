import random
playing = True
number = str(random.randint(0,9))

print("I am going to generae a number 0, 9  and you are going to have to guesse it, Game ends when u guesse the right number Give it your best shot. \n")

while playing:
    guess = input("Enter your guesse here, Give it your best shot: \n ")
    if number == guess:
        print("You got it correctly")
        print("The number was", number)
        break

    else:
        print("Try agin, keep on gving it your best shot")