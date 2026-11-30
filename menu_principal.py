from test_module import testFunction
from fastClicker import gameClicker
from Menu_gamemode import playprog


#on cree un menu principale avec "play et exit"
playing = False
choice = ""
testFunction(playing)

#test(jsp comment ca marche, voir video)
while True:
    
    print("1. PLAY")
    print("2. Quit")
    
    choice = input("Enter your choice : ")
    choice = choice.strip()
    
    if(choice == "1"):
        print("ok start program")
        playing = True
        playprog()
        #mtn il faut "activer" le play
        break
    elif (choice =="2"):
        print("bye")
        break
    else:
        print("invalid option. please try again!")
        
#ca marche? let's goooo
#mtn faut que le bouton "play" fasse qqch...comment?
#ca marche mais MTN APRES AVOIR START? CA AFFICE LES GAMEMODE ET LE CODE D4AVANT OR ON NE VEUT PAS LE "START" et " quitte"