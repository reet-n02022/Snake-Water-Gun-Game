#import random module
import random
options = ["snake","water","gun"]

#initialize variable
round_no =0
player_score=0
computer_score=0

# game loop
while True:
    # Take computer & player choice
    computer=random.choice(options)
    player=input("choose-'snake','water','gun' or 'quit' ':").lower() 
        #count round_no
    round_no +=1
    print(f"round no:{round_no}")
    print(f"computer choose {computer}")
    print(f"you choose {player}")

    # exit condition
    if(player=="quit"):
        print("you quit the game!")
        break
    # check input validation
    if(player not in options):
        print("Invalid choice! choose wisely")
        continue
    # condition to decide winner & update score
    if(player==computer):
        print("game draw") 
    else:
        if(player=="snake" and computer=="water"):
            print("Congratulations! you win")
            player_score += 1
            print(f"your score:{player_score}")

        elif(player=="water" and computer=="gun"):
            print("Congratulations! you win")
            player_score += 1
            print(f"your score:{player_score}")

        elif(player=="gun" and computer=="snake"):
            print("Congratulations! you win")
            player_score += 1
            print(f"your score:{player_score}")
        else:   
            print("Computer wins!")  
            computer_score += 1
            print(f"computer score:{computer_score}")
    
# score_card
print(f"-Final score-") 

print(f"round: {round_no}")
print(f"your score: {player_score} and computer score: {computer_score}")  

if(player_score>computer_score):
    print("congrats! you are the winner")
elif(computer_score>player_score):
    print("computer is winner! ")
else:
    print("it's a tie" )
        