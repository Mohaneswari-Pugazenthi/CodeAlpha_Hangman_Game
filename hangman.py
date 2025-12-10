import random

def hangman():
    words = ["python", "coding", "hangman", "alpha", "project"]
    word = random.choice(words)
    guessed = ["_"] * len(word)
    attempts = 6
    used = set()

    print("🔥 Welcome to Hangman!")
    print("Guess the word:")

    while attempts > 0:
        print("\nWord:", " ".join(guessed))
        print("Attempts left:", attempts)
        print("Used letters:", ", ".join(sorted(used)))

        guess = input("Enter a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Enter one valid letter.")
            continue

        if guess in used:
            print("You already used that letter.")
            continue

        used.add(guess)

        if guess in word:
            for i, char in enumerate(word):
                if char == guess:
                    guessed[i] = guess
            print("Correct!")
        else:
            attempts -= 1
            print("Wrong guess.")

        if "_" not in guessed:
            print("\n🎉 You won! The word was:", word)
            return

    print("\n❌ You lost. The word was:", word)

hangman()
