def intro():
    user_name = input("Enter your name: ")
    print(f"Welcome to the PythonVerse {user_name}")
    print("To get out of this world, complete challenges")
    print("Let's begin, Good luck 🫡")
    return user_name


def choose_path(user_name):
    print("🟢 LEVEL 1 — The Path Begins 🟢")
    print(f"You have two ways {user_name}, Left or Right, select your way")
    print("Hint: Always choose right direction")
    while True:
        choice = input("Where you wanna go: ").lower()
        if choice == "left":
            return "game_over"
        elif choice == "right":
            print("You see two boxes, Black and Blue.")
            print("Hint: Nothing comes back")
            while True:
                box_choice = input("Select your box: ").lower()
                if box_choice == "blue":
                    return "game_over"
                elif box_choice == "black":
                    print('Your question is: "What you wanna pick, a Sword or Shield?"')
                    print("Hint: Be brave")
                    while True:
                        weapon_choice = input("Please select: ").lower()
                        if weapon_choice == "sword":
                            print(f"Good luck for next round {user_name}")
                            return "sword_level"
                        elif weapon_choice == "shield":
                            return "game_over"
                        else:
                            print("Enter valid choice")
                else:
                    print("Enter valid choice")
        else:
            print("Enter valid choice")


def sword_level(user_name):
    print("🟠 LEVEL 2 — The Dragon's Lair 🟠")
    print(f"Welcome to level 2 {user_name}")
    print("Here, you saw a dragon")
    print("You wanna fight or go ahead silently?")
    print("Hint: Think about your decision")
    while True:
        decision = input("Fight or Leave?: ").lower()
        if decision == "fight":
            print("You won, Good luck for level 3 (Final level)")
            return "final_level"
        elif decision == "leave":
            print(f"Oh no, Dragon sensed you {user_name}")
            return "game_over"
        else:
            print("Enter valid choice")


def final_level(user_name):
    print("🔴 LEVEL 3 — The Final Exit 🔴")
    print(f"Welcome to final level {user_name}")
    print("Select wisely to exit the world")
    print("You wanna use the sword as Key or Break the doors to be free?")
    print("Select 'Leave' to use sword as key or 'Take' to break the doors.")
    print("Hint: Don't be greedy")
    while True:
        final_decision = input("Your final decision: ").lower()
        if final_decision == "leave":
            return "game_finish"
        elif final_decision == "take":
            print("Magical doors burned you.")
            return "game_over"
        else:
            print("Enter valid choice")


def game_finish(user_name):
    print(f"🎉 Congratulations {user_name}, You successfully completed all 3 levels of the game!")
    print("See you soon. Thank you for playing!")


def game_over():
    print("☠ Game over, Try again 💀")
    print("want to play again the creative game?")
    print("Yes/No: ", end="")
    play_again = input().lower()
    if play_again == "yes":
        main()
    else:
        print("Thank you for playing!")

def main():
    user_name = intro()
    state = choose_path(user_name)

    if state == "sword_level":
        state = sword_level(user_name)
    if state == "final_level":
        state = final_level(user_name)
    if state == "game_finish":
        game_finish(user_name)
    elif state == "game_over":
        game_over()


if __name__ == "__main__":
    main()