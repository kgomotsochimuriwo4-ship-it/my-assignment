secret_word = "boy"

while True:
    guess = (input("Guess the word: "))

    if guess == secret_word:
        print("Correct!")
        break
    else:
        print("Try again")
