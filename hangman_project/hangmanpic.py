import random
stage=['''
       _______
     |/     |
     |     (_)
     |     \|/
     |      |
     |     / \ 
     |
  ___|___        ''',
'''   _________
     |/      |
     |      (_)
     |      \|/
     |       |
     |      / 
     |
  ___|___''',
'''   _________
     |/      |
     |      (_)
     |      \|/
     |       |
     |       
     |
  ___|___''' ,
'''  __________
     |/      |
     |      (_)
     |      \|
     |       |
     |       
     |
  ___|___  ''',
'''   _________
     |/      |
     |      (_)
     |       |
     |       |
     |       
     |
  ___|___''',
'''  __________
     |/      |
     |      (_)
     |      
     |       
     |       
     |
  ___|___ ''',
'''   _________
     |/      |
     |      
     |      
     |       
     |      
     |
  ___|___''']

word_list=["paper","umbrella","lamp","house","school","college","office"]

#randomly choose a word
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

while not game_over:

    #ask the user to guess the letter
    user_guess=input("word to guess:").lower()

    #display the letter on word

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
        if lives==0:
            game_over=True
            print("you lose")


    if "_" not in display:
        game_over=True
        print("you win the game")

    print(stage[lives])



