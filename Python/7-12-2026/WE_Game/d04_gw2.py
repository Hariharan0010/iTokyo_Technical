
''' This is the solution for the GAME - WE Do - 01 

Privious code:
    This program displays Game Title, Slogan,the First palyer, player_die_vlaue, 
                                                 Coumpert Roll,Second player name and 
                                                  The Match up / Goal square,
                                                  First-turn indicator.

    This program also reads the First palyer and second player name , player_die_vlaue,
                                 Computer die vlaue, Player position and Computer position.
                                 Developed a turn preview (so players can see their order and the trial rolls already entered) 
                                 Checked Maya’s first board entry
                                 Keeped both positions across another round / 
                                 Leaved the active position unchanged on overshoot// Checked with this possibility: Win on an exact landing at
                                 Continue the main game with Maya’s
                                 Continue with the computer's next trun and again checking the finish rule check for the Computer player.
                                 Track both sides through one more round.
                                 at d03_gy5.py - Checking a computer overshoot
                                 
Current Progress:  
        Find the usable console dimensions and creating the box
'''



#Program Begins
print("Sankes and Ladders")
print("Two players race to square 100")
first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
player_position,computer_position=0,0
player_die_value,computer_die_value=0,0
print("")

#print("MAtchup:",first_player_name,"vs",second_player_name)
print(f'Matchup: {first_player_name} vs {second_player_name}')
print("\nStarting positions\nMaya: ",player_position,"\nComputer: ",computer_position)
print("Goal square: 100")
#developing the first-turn indicator
print("Next turn: ",first_player_name)
print("")

player_role = int(input(f"Enter {first_player_name}'s die [1-6]: "))
print(first_player_name," enters:",player_die_value,"→",player_role)
if(player_role==1):
    player_position+=1
    player_role=player_position
print("Position: ",first_player_name,player_position,",",second_player_name,computer_position)
print("")
coumputer_role = int(input(f"Enter {second_player_name}'s die [1-6]: "))
print(first_player_name," enters:",player_die_value," → ",player_role)

if(coumputer_role==1):
    computer_position+=1
    coumputer_role=computer_position
print("Position: ",first_player_name,player_position,",",second_player_name,computer_position)
print("")
player_role = int(input(f"Enter {first_player_name}'s die [1-6]: "))

print(f'{first_player_name} moves:{player_position} → {player_position+player_role}')
player_position+=player_role
print("")
coumputer_role = int(input(f"Enter {second_player_name}'s die [1-6]: "))

print(f'{second_player_name} moves:{computer_position} → {computer_position+coumputer_role}')
computer_position+=coumputer_role
print(f'Position: {first_player_name} {player_position}, {second_player_name} {computer_position}')

print("\nFinish-rule check")
player_position_atEnd=97
computer_position_atEnd=92
player_role = int(input(f"Enter {first_player_name}'s die [1-6]: "))
if((player_position_atEnd+player_role)<=100):
    player_position_atEnd+=player_role
else:
    print(f'{first_player_name} at {player_position_atEnd}: overshoot')
print(f'Positions: {first_player_name} {player_position_atEnd}, {second_player_name} {computer_position_atEnd}')

print("\nFinish-rule check , Second Chance to Maya(# for checking the Finish rule logic logic)")
player_position_atEnd=97
computer_position_atEnd=92
player_role_atEnd = int(input(f"Enter {first_player_name}'s die [1-6]: "))
if((player_position_atEnd+player_role_atEnd)<=100):
    player_position_atEnd+=player_role_atEnd
else:
    print(f'{first_player_name} at {player_position_atEnd}: overshoot')
print(f'Positions: {first_player_name} {player_position_atEnd}, {second_player_name} {computer_position_atEnd}')

print("\nMain game resumes")
player_role=int(input(f'Enter {first_player_name}\'s die[1-6]: '))
temp=player_position
player_position+=player_role
print(f'{first_player_name} moves: {temp} → {player_position}')
print(f'Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}')

computer_role=int(input(f'\nEnter {second_player_name}\'s die[1-6]: '))
temp=computer_position
computer_position+=computer_role
print(f'{second_player_name} moves: {temp} → {computer_position}')
print(f'Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}')

player_role=int(input(f'\nEnter {first_player_name}\'s die[1-6]: '))
temp=player_position
player_position+=player_role
print(f'{first_player_name} moves: {temp} → {player_position}')
print(f'Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}')

computer_role=int(input(f'\nEnter {second_player_name}\'s die[1-6]: '))
temp=computer_position
computer_position+=computer_role
print(f'{second_player_name} moves: {temp} → {computer_position}')
print(f'Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}')
 
 
 #py4.

print("\nFinish-rule check , for Computer role.") 
player_position_atEnd=94
computer_position_atEnd=98
computer_role_at_end = int(input(f"Enter {second_player_name}'s die [1-6]: "))
if((computer_position_atEnd+computer_role_at_end)<=100):
    computer_position_atEnd+=computer_role_at_end
else:
    print(f'{second_player_name} at {computer_position_atEnd}: overshoot')
print(f'Positions: {first_player_name} {player_position_atEnd}, {second_player_name} {computer_position_atEnd}')

print("\nPrinting columns and rows.")
columns = 100
rows=30
print("\nUsable width:",columns," columns")
print("Usable height:",rows," rows")
for height in range(1,rows+1):
    for width in range(1,columns+1):
        if(height==1 or height==rows):
            if(width==1 or width==columns):
                print("+",end='')
            else:
                print("-",end='')
        elif(width==1 or width==columns or width == columns//2):
            print("|",end='')
        else:
            print(" ",end="")
    print(end='\n')


#Program Ends   