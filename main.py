import random # random module which helps to choose the random number between 1,-1,0
import os
from colorama import Fore,Back,Style,init # install colorama by "pip install colorama " before running it.
init(autoreset=True)
computer = random.choice([1,-1,0])#here how we define it
if os.name=="nt":
    c="cls"
else :
    c="clear"
os.system(c)
while True:
    print(Style.BRIGHT+Fore.CYAN+"SnakeWaterGun Game".center(40))
    print("-----------------CHOOSE-----------------\n S for Snake 🐍\n W for Water 💧\n G for Gun 🔫")

    youstr=input("Enter your choice:-").strip().upper()#users input in S,s,G,g,W,w

    yourdict={"S":1,"W":-1,"G":0}#Dictionary which save the string with the numbers
    reversedict={1:"SNAKE",-1:"WATER",0:"GUN"}#this is dictionary which saves the number with the string like REVERSE of the dic1

    you=yourdict[youstr] # here we have a"you"name variable which helps to store the key-value pair between the input and created dictionary

    print(f"You chose:-{reversedict[you]} \nComputer chose:-{reversedict[computer]} ")#Here we show whom choos to who

    if(computer == you):
     print("***TIE***")
    else:
        if (computer == 1 and you == -1):
            print(Fore.RED +Style.BRIGHT+"You lose!")
        elif(computer == -1 and you == 0):
            print(Fore.RED +Style.BRIGHT+"You lose***")
        elif(computer == 0 and you == 1):
            print(Fore.RED +Style.BRIGHT+"You lose")
        elif (computer == -1 and you == 1):
            print(Fore.RED +Style.BRIGHT+"You Win")
        elif(computer == 0 and you == -1):
            print(Fore.RED +Style.BRIGHT+"You Win")
        elif(computer == 1 and you == 0):
            print(Fore.RED +Style.BRIGHT+"You Win")
        else:
            print(Fore.RED +Style.BRIGHT+"! SOMETHING WENT WRONG !")

    again=input("Wanna Play Again ? (y/n)").strip().upper()
    if again=="Y" or again=="YES":
        os.system(c)
        continue
    else :
        os.system(c)
        print("Thanks For Playing..".center(40))
        break

