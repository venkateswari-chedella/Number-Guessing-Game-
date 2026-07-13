import random
# NAME PAGE
def ask_gamer_name():
    print("🎮 PLAYER REGISTRATION")
    name = input("Enter your name: ").strip().title()
    if not name:
        name = "Player"
    print(f"\n👋 Welcome{name}!")
    return name


# LOGIN PAGE 
def login_page():
    print("\n🔐 LOGIN PAGE")
    print("==============")

    USERNAME = "admin"
    PASSWORD = "1234"

    for attempt in range(3):
        user = input("Username: ")
        pwd = input("Password: ")

        if user == USERNAME and pwd == PASSWORD:
            print("✅ Login Successful!")
            return True
        else:
            print("❌ Invalid credentials\n")

    print("🚫 Too many attempts. Access denied.")
    return False


#GAME INTRO PAGE 
def game_intro(player_name):
    print("\n🎯 SMART AI NUMBER GUESSING GAME 🎯")
    print(f"Logged in as: {player_name}\n")


#LEVEL SELECTION
def choose_level():
    print("Select Difficulty Level:")
    print("1. Easy   (1–20, 6 lives)")
    print("2. Medium (1–50, 8 lives)")
    print("3. Hard   (1–100, 10 lives)")

    while True:
        choice = input("Enter 1 / 2 / 3: ")
        if choice == "1":
            return 1, 20, 6
        elif choice == "2":
            return 1, 50, 8
        elif choice == "3":
            return 1, 100, 10
        else:
            print("❌ Invalid choice")


#  GAME PAGE 
def play_game(player_name):
    low, high, lives = choose_level()
    secret = random.randint(low, high)
    attempts = 0

    print(f"\n🤖 {player_name}, selected a number between {low} and {high}")

    while lives > 0:
        try:
            guess = int(input(f"{player_name}, guess ({low}-{high}): "))
        except ValueError:
            print("⚠️ Numbers only")
            continue

        attempts += 1
        lives -= 1

        if guess == secret:
            score = (lives + 1) * 20
            print("\n🎉 YOU WON!")
            print(f"🏆 Player: {player_name}")
            print(f"⭐ Score: {score}")
            print(f"📊 Attempts: {attempts}")
            return

        if guess < secret:
            low = guess + 1
            print("⬆️ Too Low")
        else:
            high = guess - 1
            print("⬇️ Too High")

        print(f"🤖 AI Hint → Range: {low} to {high}")
        print(f"❤️ Lives left: {lives}\n")

    print("\n💀 Game Over")
    print(f"🎮 Player: {player_name}")
    print(f"🔐 Correct Number: {secret}")


#MAIN APP CONTROLLER
def main():
    print("🎮 WELCOME TO PYTHON GAME APP\n")

    player_name = ask_gamer_name()     # PAGE 0 → NAME

    if login_page():                  # PAGE 1 → LOGIN
        game_intro(player_name)       # PAGE 2 → GAME DASHBOARD

        while True:
            play_game(player_name)
            again = input("\nPlay again? (yes/no): ").lower()
            if again != "yes":
                print(f"\n👋 Goodbye, {player_name}! Logged out.")
                break


main()