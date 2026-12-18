name= input("Type your name : ")
print(f"welcome {name} to this adventure!")

answer=input("You are on a dirt road , it has come to an end and you can go left or right, which hway would you like to go?  ")
if answer=="left":
     answer= input("You come to a river , you can walk around it or swim to across? Type (swim, walk ): ")
     if answer== "swim" :
      print("You swam accross and were eating by huge snak ")

     elif answer == "walk" : 
      print("you walk for many miles , ran out of water and you lost the game ")

     else:
      print("Not a valid choice")

elif answer=="right":
     answer= input("You come to a bridge, it look woodly, do you want to cross it or head back ( back / cross) : ")
     if answer== "cross" :
        answer=input("You met a stanger talk to him or not ?(talk , no )")
        if answer=="talk":
           print("The stranger gave you a gold ,YOU WON ✔️")

        elif answer=="no":
           print("The stranger feel ofended ,YOU LOSE ")

        else:
           print("Not a vaild choice ")
     elif answer == "back" : 
        print("You get sick and died , YOU LOSE GAME OVER ")
     
     else:
        print("Not a valid choice")

else:
     print("Not a vaild option you lose :( ")

