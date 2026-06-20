import random

while True:
    user_action = input("Enter a choice(Rock, Paper, or Scissors), :"  )
    possible_actions =  ["Rock", "Paper", "Scissors"]
    computer_actions = random.choice(possible_actions)
    
    print(f"You chose {user_action} and the computer chose {computer_actions}.")

    if user_action ==  computer_actions:
        print(f"Both of you chose {user_action} its a draw!")
    elif user_action == "rock":
        if computer_actions == "scissors":
            print("Rock Smashes Scissiors you win")
        else:
            print("Paper catches rock you loose")
    elif user_action ==  "paper":
        if computer_actions == "rock":
            print("Paper Catches rock You Win")
        else:
            print("Scissors cuts Paper, You loose")
    elif user_action == "scissors":
        if computer_actions == "paper":
            print("Scissors cuts paper, You win")
        else:
            print("Rock smashes scissors, You loose")

    play_again = input("Do you want to play again? (y or n): ")
    if play_again != "y":
        break
