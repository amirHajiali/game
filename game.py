target=0
counter = 0
user=input("press q for exit the game. and press enter for hit the target.")
while True:
    counter=+1
    if user== "q":
        print("the end")
        break
    if user == "":
        counter=+1
        print("you are lucky")
        break