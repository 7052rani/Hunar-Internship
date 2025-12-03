import random
game_img = [
    "👊 Rock",
    "🤚 Paper",
    "✌ Scissors"]
user_choice = int(input("Enter Your Choice (0 = Rock, 1 = Paper, 2 = Scissors): "))
if user_choice not in [0, 1, 2]:
    print("Invalid choice! You lose.")
else:
    print("\n You chose:", game_img[user_choice])

    computer_choice = random.randint(0, 2)
    print("Computer chose:", game_img[computer_choice], "\n")
    # Game Logic
    if user_choice == computer_choice:
        print("It's a draw!")
    elif (user_choice == 0 and computer_choice == 2) or \
         (user_choice == 1 and computer_choice == 0) or \
         (user_choice == 2 and computer_choice == 1):
        print("You Win! 🎉")
    else:
        print("You Lose! 😢")
