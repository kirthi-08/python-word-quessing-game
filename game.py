import random
from words import word_list
def play_games():
    secret_word=random.choice(word_list)
    print('welcome to the word playing game')
    attempts=5
    while True:
     guess=input('guess the word your options are python, apple, tiger, school, laptop]')
    
     if guess==secret_word:
        print('correct! you got the correct word')
        print('congratulations!you guessed the word')
        break
     else:
        attempts-=1
        print('wrong guess attemps remaing=',attempts)
        if attempts==0:
           print('game over!')
           print('the secret word was',secret_word)
           break
play_games()







    

