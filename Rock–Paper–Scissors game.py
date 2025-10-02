import random

choices = ['rock', 'paper', 'scissors']
emojis = {
    "rock": "✊",
    "paper": "✋",
    "scissors": "✌️"
}

user_score = 0
computer_score = 0 
rounds = int(input("How many points to win the game? ")) 

while user_score < rounds and computer_score < rounds:
    user_choice = input("Enter rock(r), paper(p), or scissors(s): ").lower()
    mapping = {"r":"rock", "p":"paper", "s":"scissors"}
    user_choice = mapping.get(user_choice, user_choice)

    if user_choice not in choices and user_choice != "quit":
        print("Invalid choice. Please try again.")
        continue

    if user_choice == "quit":
        print("Game over! You quit.")
        break

    computer_choice = random.choice(choices)
    print(f"You chose {user_choice} {emojis[user_choice]}, Computer chose {computer_choice} {emojis[computer_choice]}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'paper' and computer_choice == 'rock') or \
         (user_choice == 'scissors' and computer_choice == 'paper'):
        print("🎉 You win this round!")
        user_score += 1 
    else:
        print("💻 Computer wins this round!")
        computer_score += 1

    print(f"Score → You: {user_score}, Computer: {computer_score}\n")

print(f"🏆 Final Score - You: {user_score}, Computer: {computer_score}")
