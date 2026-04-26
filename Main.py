import game_logic

choices_map = {'1': 'stone', '2': 'paper', '3': 'scissor'}

def play_round():
    print("\n1. Stone  2. Paper  3. Scissor")
    user_input = input("Your choice (1-3): ").strip()

    if user_input not in choices_map:
        print("Invalid choice!")
        return

    user_choice = choices_map[user_input]
    computer_choice = game_logic.get_computer_choice()
    result = game_logic.determine_winner(user_choice, computer_choice)

    print(f"You: {user_choice} | Computer: {computer_choice}")

    if result == 'tie':
        print("It's a Tie!")
    elif result == 'user':
        print("You Win!")
    else:
        print("Computer Wins!")

while True:
    print("\n1. Play  2. Exit")
    choice = input("Select (1-2): ").strip()

    if choice == '1':
        play_round()
    elif choice == '2':
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
