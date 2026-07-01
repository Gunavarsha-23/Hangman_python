import random
#import hangman_art
from hangman_art import stage
#import hangman_words
from hangman_words import word_list
from hangman_art import logo


#randomly choose a word

#guess_word=random.choice(hangman_words.word_list)
guess_word=random.choice(word_list)
print(guess_word)

#placeholder
placeholder=""
word_len=len(guess_word)
for position in range(0,word_len):
    placeholder+='_'
print(placeholder)

game_over= False
correct_letter=[]
lives=6

print(logo)
while not game_over:
    print(f"**********************************{lives}/6 lives left****************************************")


    #ask the user to guess the letter
    user_guess=input("word to guess:").lower()
    
    #display the letter on word
    if user_guess in correct_letter:
        print(f"you've already guessed{user_guess}")


    #checing process
    display=""
    for letter in guess_word: 
        if letter ==user_guess:
            display+=letter
            correct_letter.append(letter)
        elif letter in correct_letter:
            display+=letter
        else:
            display+="_"
    print(display)

    if user_guess not in guess_word:
        lives-=1
        print(f"you guessed {user_guess}is not present on word")

        if lives==0:
            game_over=True
            print("*****************you lose*****************")
            print(f"the word is{guess_word}")


    if "_" not in display:
        game_over=True
        print("*******************you win***************")

    print(stage[lives])



