
''' This is the solution for the GAME - WE Do - 01 

Privious code:
    This program displays Game Title, Slogan,the First palyer, player_die_vlaue, 
                                                 Coumpert Roll,Second player name and 
                                                  The Match up

    This program also reads the First palyer and second player name , player_die_vlaue,
                                 Computer die vlaue, Player position and Computer position

Current Progress: 
        Adding Goal square.
'''



#Program Begins
print("Sankes and Ladders")
print("Two players race to square 100")
first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
player_die_value=int(input("Enter player die [1-6]: "))
print("Player roll: ",int(player_die_value))
computer_die_value=int(input("Enter Computer die [1-6]: ")) 
print("Computer roll: ",int(computer_die_value))
player_position,computer_position=0,0
print("")
print("Setup and rolls")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
print("Player roll: ",int(player_die_value))
print("Computer roll: ",int(computer_die_value))
print("")
#print("MAtchup:",first_player_name,"vs",second_player_name)
print(f'Matchup: {first_player_name} vs {second_player_name}')
print("\nStarting positions\nMaya: ",player_position,"\nComputer: ",computer_position)
print("\nGoal square: 100")
#Program Ends