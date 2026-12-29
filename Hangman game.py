import random
def play_game():
    names=["vennela","vivek","surya","raviteja","laxmi"]
    secret_word=random.choice(names)
    letters=['_'] * len(secret_word)
    remaining_attempts=6
    guessed_letters=[]
    while remaining_attempts>0 and '_' in letters:
        print(letters)
        guessed_letter=input().lower()
        if guessed_letter in guessed_letters:
            print("the gussed letter already exists")
        else:
            guessed_letters.append(guessed_letter)
            if guessed_letter in secret_word:
                for i in range(len(secret_word)):
                    if secret_word[i] == guessed_letter:
                        letters[i]=guessed_letter
            else:
                remaining_attempts-=1
                print("incorrect letter")
                print(remaining_attempts)
    if '_' not in letters:
        print("Congratulations! You WON!")
        print("The word was:", secret_word)
    else:
        print("Game Over! You LOST!")
        print("The correct word was:", secret_word)
play_game()

