'''
제목(title): 숫자 마추기(Number Guessing)

설명(Description):컴퓨터가 무작위(1 ~ 1000) 숫자를 하나 정하고
플레이어는 그 숫자를 마춰야 합니다(언젠가 플레이어가 난이도를 정할수 있도록 업그레이드 하겠습니다)
(The computer chooses a random number,(1~1000) and the player needs to guess the number.(I will upgrade the game when 
I have time so that players can choose the level))

플레이어의 숫자가 더 크면 Down,
플레이어의 숫자가 더 작으면 Up이라고 힌트를 줍니다.
(The computer gives a hint to the player telling up if the number is low compared to the answer and
down if the number is higher.)

정답을 맞추면 몇번만에 맞췄는지 알려줍니다.(If you guess the answer, the computer tels you how many turns
it took you to match it.)

작성자(producer): apex code(Alias)

ps: input을 넣을수있는 공간은 터미널을 보시면 됩니다

'''

import random
computer = random.randint(1,1000)

def main():
    total_guess = 1
    
    
    print(" == Up & Down Number Guessing == ")
    
    computer = random.randint(1, 1000)
    
    player = input("Choose a number between 1 and 1,000: ")
    

    while not player.isdigit():
        print("Sorry. You could only enter numbers.")
        player = input("Choose a number between 1 and 1,000: ")
    
    
    player = int(player)
    
    while computer != player :
        total_guess = total_guess + 1
        if player < computer:
            print("Too small! You should go up!")
        
        else: 
            print("Too Big!! Retry in a smaller number!")

        player = input("Choose a number between 1 and 1,000: ")
    

        while not player.isdigit():
            print("Sorry. You could only enter numbers.")
            player = input("Choose a number between 1 and 1,000: ")
    
    
        player = int(player)
        
    print ("you got it right you are a legend!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    print ("finished players in the world : ??? ")
    print ("tries : 1!!!","real:",total_guess)
    
    
    
    
if __name__ == "__main__" :
    main()
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
            
  
        