'''
stone=1
paper=0
scissors-1
'''
import random
computer=random.choice([1,-1,0])
rohit=input("Enter the stone(s) or paper(p) or scissors(sc): ")
youDict={"s":1, "p":0, "sc":-1}

you=youDict[rohit]

if (computer == you):
    print("Draw")
elif(computer == 1 and you==-1):
    print("You lose!")
elif(computer == 1 and you ==0):
    print("You Win!")
elif(computer == -1 and you ==0 ):
    print("You lose!")
elif(computer == -1 and you ==1):
    print("You Win!") 
elif(computer == 0 and you ==1):
    print("You lose!")
elif(computer ==0 and you == -1):
    print("You Win")
else:
    print("You entered wrong input")