
print("Welcome to my quick quiz game ! ")
playing=input("Do you want to play ? ")

if playing.lower() !="yes":
    quit()

else :
    print("Ok lets start ✔️")
    score =0
#Q1
answer=input("what is the oldest known civilzation in history?")
if answer.lower()=="sumerian":
    print("corect")
    score +=1
else :
    print("Incorect")

#Q2
answer=input("who was the leader that brought down the western Roman Empire?")
if answer.lower()=="odoacre":
    print("correct")
    score +=1
else :
    print("Incorrect")

#Q3
answer=input("who is the commander who Defeated Napoleon in 1815 ?")
if answer.lower()=="duke of wellington":
    print("correct")
    score +=1
else :
    print("Incorrect")

#Q4
answer=input("whick ancient civilization invented cuneiform script ?")
if answer.lower()=="sumerian":
    print('correct')
    score +=1
else :
    print("Incorrect")

#Q5
answer=input ("what is the name of the city that served as the capital of the Byzantine empire ?")
if answer.lower()=="constantinople":
    print("correct")
    score +=1
else :
    print("Incorrect")


print("You got "+ str((score/5)*100) +" %.")