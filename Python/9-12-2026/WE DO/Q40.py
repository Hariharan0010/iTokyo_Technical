player1_position,player2_position=0,0
goal=int(input("Enter the Goal Position: "))
while(True):
    player1_role=int(input("Player 1 // Enter the Role [1-6]: "))
    if(player1_role>0 and player1_role<=6):
        if(player1_position==0 and player1_role!=1):
            player1_position=player1_position
            print("Player 1's Current Position : ",player1_position,end='\n\n')
            continue
        else:
            if(player1_position+player1_role==goal):
                print("The Winner is Player1")
                break
            elif(player1_position+player1_role<goal):
                player1_position+=player1_role
                print("Player 1's Current Position : ",player1_position,end='\n\n')
            else:
                player1_position=player1_position
                print("Player 1's Current Position : ",player1_position,end='\n\n')
    else:
         print("Please enter only the Die value of Role between 1 to 6.")
         
    
    player2_role=int(input("Player 2 // Enter the Role [1-6]: "))
    if(player2_role>0 and player2_role<=6):
        if(player2_position==0 and player2_role!=1):
            player2_position=player2_position
            print("Player 2's Current Position : ",player2_position,end='\n\n')
            continue
        else:
            if(player2_position+player2_role==goal):
                print("The Winner is Player2")
                break
            elif(player2_position+player2_role<goal):
                player2_position+=player2_role
                print("Player 2's Current Position : ",player2_position,end='\n\n')
            else:
                player2_position=player2_position
                print("Player 2's Current Position : ",player1_position,end='\n\n')
    else:
        print("Please enter only the Die value of Role between 1 to 6.")
        