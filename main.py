import random

print("Welcome to Animal Detective!")
print("Let's see if you can guess the animal!")
player_name = input("What is your name, detective? ")
print("Good luck,", player_name)
animals = [
    {
        "name": "fox",
        "category": "mammal",
        "clues": ["I am a mammal.", "I have a bushy tail.", "I am known for being clever."],
        "facts": {"habitat": "forests and grasslands", "diet": "omnivore"}
    },
    {
        "name": "owl",
        "category": "bird",
        "clues": ["I am a bird.", "I am active at night.", "I can rotate my head remarkably far."],
        "facts": {"habitat": "forests", "diet": "carnivore"}
    },
    {
        "name": "dolphin",
        "category": "mammal",
        "clues": ["I live in water.", "I use echolocation.", "I am highly social."],
        "facts": {"habitat": "oceans", "diet": "carnivore"}
    },
    {
        "name": "elephant",
        "category": "mammal",
        "clues": ["I am very large.", "I have a trunk.", "I have excellent memory."],
        "facts": {"habitat": "savannas and forests", "diet": "herbivore"}
    },
    {
        "name": "penguin",
        "category": "bird",
        "clues": ["I cannot fly.", "I am adapted to cold environments.", "I waddle when I walk."],
        "facts": {"habitat": "Southern Hemisphere", "diet": "carnivore"}
    }
]
secret_animal = random.choice(animals)

print("I have selected an animal!")
print("Your challenge is to guess it.")
print("I have selected an animal!")
print("Your challenge is to guess it.")
print("\nChoose your difficulty:")
print("1. Easy")
print("2. Medium")
print("3. Hard")

difficulty = input("Enter 1, 2, or 3: ")

if difficulty == "1":
    attempts = 5
    score = 10
elif difficulty == "2":
    attempts = 3
    score = 20
elif difficulty == "3":
    attempts = 2
    score = 30
else:
    print("Invalid choice. Defaulting to Easy.")
    attempts = 5
    score = 10

print("You have", attempts, "attempts.")

clue_index = 0
guess_history = []
guessed_correctly = False

while attempts > 0 and not guessed_correctly:
    print("\nClue:", secret_animal["clues"][clue_index])

    guess = input("Your guess (or type 'quit'): ").lower().strip()

    if guess == "quit":
        break

    guess_history.append(guess)

    if guess == secret_animal["name"]:
        guessed_correctly = True
        print("Correct! You solved the mystery!")
        print("Your score is:", score)

    else:
        attempts -= 1
        print("Wrong guess!")

        if attempts > 0:
            clue_index = min(clue_index + 1, len(secret_animal["clues"]) - 1)
            print("Attempts remaining:", attempts)

if not guessed_correctly:
    print("Game over!")
    print("The animal was:", secret_animal["name"])

if not guessed_correctly:
    print("Game over!")
    print("The animal was:", secret_animal["name"])

print("\nAnimal facts:")
print("Habitat:", secret_animal["facts"]["habitat"])
print("Diet:", secret_animal["facts"]["diet"])

print("\nYour guesses:", guess_history)

if len(guess_history) > 0:
    print("First guess:", guess_history[0])
    print("Last guess:", guess_history[-1])
    print("Recent guesses:", guess_history[-2:])
while True:
    play_again = input("\nPlay again? (yes/no): ").lower().strip()

    if play_again == "yes":
        print("\nRestarting Animal Detective!")
        break

    elif play_again == "no":
        print("Thanks for playing Animal Detective,", player_name)
        break

    else:
        print("Please enter yes or no.")






