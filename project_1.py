# '''
# 1 = snake
# -1 = water
# 0 = Gun

# '''
# import random
# computer = random.choice([1,-1,0])
# yourStr = input("Enter your Choice:")
# youDict = {"s" : 1, "w" : -1, "g" : 0}
# reverseDict = {1:"Snake", -1:"Water", 0:"Gun"}

# you = youDict[yourStr]

# print(f"You Chose {reverseDict[you]}\nComputer Chose {reverseDict[computer]}")
 
# if(computer==you):
#     print("It's a Draw")

# else:
#     if(computer == -1 and you == 1):
#         print("You win!")
#     elif(computer == -1 and you == 0):
#         print("You loose!")
#     elif(computer == 1 and you == 0):
#         print("You win!")
#     elif(computer == 1 and you == -1):
#         print("You loose!")
#     elif(computer == 0 and you == -1):
#         print("You win!")
#     elif(computer == 0 and you == 1):
#         print("You loose!")
#     else:
#         print("Something went wrong.")



import random

computer = random.choice([1,-1,0])
yourStr = input("Enter Your Choice: ")
youDict = {"s": 1, "w" : -1, "g" : 0}
reverseDict = {1 : "Snake", -1 : "Water", 0 : "Gun"}

you = youDict[yourStr]

print(f"You Chose {reverseDict[you]}\n Computer chose {reverseDict[computer]}")

if(computer == you):
    print("Its a Draw!")

else:
    if(computer == 1 and you == -1):
        print("You Loose!")
    elif(computer == -1 and you == 1):
        print("You win!")
    elif(computer == 1 and you == 0):
        print("You Win!")
    elif(computer == -1 and you == 0):
        print("You Loose!")
    elif(computer == 0 and you == -1):
        print("You Win!")
    elif(computer == 0 and you == 1):
        print("You Loose!")
    else:
        print("Something went wrong!")