import random
import os
import sys


def user_settings():
    print("Difficulty levels:")
    print("\t1. Too young to die (6 lives)")
    print("\t2. Bring it on (4 lives)")
    print("\t3. Death wish (2 lives)")
    difficulty_settings = input("Choose your destiny! ")
    if (str(difficulty_settings) == "1"):
        lives = 6
        print("\nYou have chosen to be a wuss and will receive 6 lives.")
    elif (str(difficulty_settings) == "2"):
        lives = 4
        print("\nYou have chosen to show us what you got and will receive 4 lives.")
    elif (str(difficulty_settings) == "3"):
        lives = 2
        print("\nYou have chosen to meet your maker and will receive 2 lives.")
    else:
        lives = 6
        print("\nI can see your hands are shaking so let me give you 6 lives")
    return lives


def get_word():
    file_path = "countries-and-capitals.txt"
    if os.path.isfile(file_path):
        text_file = open(file_path, "r")
        data = text_file.readlines()
        text_file.close()
        line = random.choice(data)
        word = random.choice(line.split(" | "))
    return word.capitalize()


def print_hidden_word(word, guessed_letters):
    new_word = ""
    for i in word:
        if i == " ":
            new_word += i
        elif i == "-":
            new_word += i
        elif i.upper() in guessed_letters:
            new_word += i
        else:
            new_word += "_"
    return new_word


def play(word, lives):
    g = False
    guessed_letters = []
    guessed_words = []
    wrong_letters = []
    while lives == 6 and not len(word) <= 5:
        difficulty = 0
        word = get_word() 
    while lives == 4 and not len(word) >= 6 or not len(word) <= 8:
        difficulty = 1
        word = get_word()
    while lives == 2 and not len(word) >= 9:
        difficulty = 2
        word = get_word()
    print("Start!")
    print(graphics_hangman(lives, difficulty))
    print(print_hidden_word(word, guessed_letters))
    print("\n")
    while not g and lives > 0:
        guess = input("Choose a letter or word:").upper()
        if guess == "QUIT":
            sys.exit("Good-bye")
        if len(guess) == 1 and guess.isalpha():
            if guess in guessed_letters:
                print("You already guessed the letter: ", guess)
            elif guess not in word.upper():
                wrong_letters.append(guess)
                print(guess, ': not in the word!')
                print("\n")
                print(wrong_letters)
                lives -= 1
                if lives == 1: 
                    print('You have only', lives, 'life left!')
                else:
                    print('You have only', lives, 'lives left!')
                guessed_letters.append(guess)
            else:
                print("Amazing! ", guess, 'is in the word!')
                guessed_letters.append(guess)
                print_hidden_word(word, guessed_letters)
                if "_" not in list(print_hidden_word(word, guessed_letters)):
                    g = True
        elif len(guess) == len(word) and guess.isalpha():
            if guess in guessed_words:
                print("You already guessed the letter: ", guess)
            elif guess != word:
                print(guess, " isn't the word!")
                lives -= 1
                guessed_words.append(guess)
            else:
                g = True
        else:
            print("Not valid!")
        print(graphics_hangman(lives, difficulty))
        print(print_hidden_word(word, guessed_letters))
        print("\n")
    if g:
        print("Congrats! You won")
    else:
        print('You ran out of lives. The word was ' + word + ' Try again!')


def graphics_hangman(lives, difficulty):
    GRAPH_HANGMAN = [["""
   +---+
       |
       |
       |
      ===""", """
   +---+
   O   |
       |
       |
      ===""", """
   +---+
   O   |
   |   |
       |
      ===""", """
   +---+
   O   |
  /|   |
       |
      ===""", """
   +---+
   O   |
  /|\  |
       |
      ===""", """
   +---+
   O   |
  /|\  |
  /    |
      ===""", """
   +---+
   O   |
  /|\  |
  / \  |
      ==="""], ["""
   +---+
       |
       |
       |
      ===""",  """
   +---+
   O   |
       |
       |
      ===""", """
   +---+
   O   |
   |   |
       |
      ===""", """
   +---+
   O   |
  /|\  |
       |
      ===""", """
   +---+
   O   |
  /|\  |
  / \  |
      ==="""], ["""
   +---+
       |
       |
       |
      ===""", """
   +---+
   O   |
  /|\  |
       |
      ===""", """
   +---+
   O   |
  /|\  |
  / \  |
      ==="""]]
    return GRAPH_HANGMAN[difficulty][-lives-1]


def main():
    print("\t Welcome to Hangman!")
    word = get_word()
    lives = user_settings()
    play(word, lives)
    while input("Do you want to play again? (Y/N)").upper() == 'Y':
        word = get_word()
        lives = user_settings()
        play(word, lives)


if __name__ == "__main__":
    main()
