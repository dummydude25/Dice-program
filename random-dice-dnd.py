import random
dice=input("What dice you wanna use?(eg: 'd[number]'):")        #Read the type of dice 
dice=dice.split("d")                                            #Split between the "d" and the number
d=int(dice[1])                                                  #Make the number to an int(), not a str()
print(random.randint(1,d))                                      #Roll and say!!!