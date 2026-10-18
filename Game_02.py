import random
leaderboard_names = []
leaderboard_guesses = []

running = True
while running:
    print("🎯 Welcome to the Guessing Game! 🎯")
    print("1. Play Game")
    print("2. View Leaderboard")
    print("3. Exit")
    choice = input("Select an option (1 - 3): ")
    
    if choice == "1":
        name = input("Enter username: ")
        if name == "":
            name = "Player"
            
        secret_number = random.randint(1, 100)
        guesses = 0
        game_over = False
        
        print(f"Hello {name}! I am thinking of a number between 1 and 100")
        
        while game_over == False:
            user_input = input("Take a guess: ")
            
            if user_input.isdigit() == False:
                print("Please enter a valid number ")
            else:
                guess = int(user_input)
                guesses = guesses + 1
                
                if guess < secret_number:
                    print("Too low!")
                elif guess > secret_number:
                    print("Too high!")
                else:
                    print("You got it!")
                    print("Total guesses:", guesses)
                    
                    leaderboard_names.append(name)
                    leaderboard_guesses.append(guesses)
                    game_over = True
                    
        print("\n=== LEADERBOARD ===")
        for i in range(len(leaderboard_names)):
            print(leaderboard_names[i], "-", leaderboard_guesses[i], "guesses")
        print("===================\n")
                    
    elif choice == "2":
        print("\n=== LEADERBOARD ===")
        if len(leaderboard_names) == 0:
            print("No scores yet!")
        else:
            for i in range(len(leaderboard_names)):
                print(leaderboard_names[i], "-", leaderboard_guesses[i], "guesses")
        print("===================\n")
        
    elif choice == "3":
        print("Goodbye!")
        running = False
    else:
        print("Invalid choice, try again.")
