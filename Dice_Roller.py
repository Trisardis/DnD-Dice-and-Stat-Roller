# A dice roller to either allow free rolling or to roll a set of stats
import random

dice_list = ['D4', 'D6', 'D8', 'D10', 'D10p', 'D12', 'D20']
free_roll_options = ["Free roll", "Free", "Fr"]
roll_stats_options = ["Roll stats", "Stats", "Rs"]
posative_opperations = ["Add", "Addition", "Plus", "+", "A", "P"]
negative_opperations = ["Subtract","Subtraction", "Minus", "-", "S", "M"]
total_ammount_rolled = 0


def DiceRoll(dice): # Rolls a single given dice
        if (dice == 'D4'):
            return random.randint(1, 4) # The number the dice lands on
        elif (dice == 'D6'):
            return random.randint(1, 6) # The number the dice lands on
        elif (dice == 'D8'):
            return random.randint(1, 8) # The number the dice lands on
        elif (dice == 'D10'):
            return random.randint(1, 10) # The number the dice lands on
        elif (dice == 'D10p'):
            return (random.randint(1, 10))*10 # The number the dice lands on times 10 to give percentage
        elif (dice == 'D12'):
            return random.randint(1, 12) # The number the dice lands on
        elif (dice == 'D20'):
            return random.randint(1, 20) # The number the dice lands on
def FreeRoll(): # Free rolling dice
    total_ammount_rolled = 0
    dice = GetDiceToRoll()
    number_of_rolls = GetNumberOfRolls()
    dice_rolled = 0
    while dice_rolled < int(number_of_rolls):
        dice_rolled += 1
        roll = DiceRoll(dice) # Roll the dice
        print("You rolled a: " + f"{roll}")
        total_ammount_rolled += roll # Add the roll to the total amount
    print("Your total rolled is: " + f"{total_ammount_rolled}")
    total_ammount_rolled = Modify(total_ammount_rolled) # See if the user wants to add any modifications
    RollAgain(total_ammount_rolled) # See if the user wants to roll again adn roll if so
def GetDiceToRoll(prompt="Which dice would you like to roll: "): # Gets the dice the user wants to roll
    while True:
        print("Select a Dice to roll from the list")
        print("D4, D6, D8, D10, D10p, D12, D20")
        user_input = input(prompt).capitalize() # Get the dice the user wants
        if user_input not in dice_list: # Check if user selected a valid dice
            print(f"{user_input} is not a valid dice")
        else:
            return user_input
def GetNumberOfRolls(prompt="How many times would you like to roll the dice: "): # Gets how many times the user wants to roll a dice
    while True:
        user_input = input(prompt).capitalize() # Get the number of times the user wants to roll the dice
        if user_input.isdigit(): # Checks if the user entered a valid number
            number = int(user_input)
            if number > 0:
                return number
            else:
                print("Please enter a number greater than zero.")
        else:
            print("Invalid input. Please enter a positive integer.")
def Modify(total_ammount_rolled, prompt="Would you like to add any modifiers? "):  # Check if the user has any modifiers to add to the roll
    while True:
        modifiers = input(prompt).capitalize()
        if modifiers == 'Yes' or modifiers == 'Y':
            while True:
                opperation = input("Are you looking to add or subtract a modifier? ").capitalize()
                if opperation in posative_opperations:
                    total_ammount_rolled += int(input("How much do you want to add? "))
                    print("Your new total is: " + f"{total_ammount_rolled}")
                    return total_ammount_rolled
                elif opperation in negative_opperations:
                    amount_to_modify = int(input("How much do you want to subtract? "))
                    total_ammount_rolled -= amount_to_modify
                    print("Your new total is: " + f"{total_ammount_rolled}")
                    return total_ammount_rolled
                else:
                    print(f"{opperation}" + " is not a valid opperation. Please select a valid opperations")
        elif modifiers == 'No' or modifiers == 'N':
            return total_ammount_rolled
        else:
            print("Please enter either Yes or No")

        
def Roll(): # Start Rolling
    while True:
        print("Select an option from the list below:")
        print("Free Roll, Roll Stats")
        roll_option = input().capitalize()
        if roll_option in free_roll_options:
            FreeRoll() # Roll until the user is done rolling
            NewDiceRoll()
            return
        elif roll_option in roll_stats_options:
            RollStats() # Roll the base stats for a new character
            return
        else:
            print(f"{roll_option} "+ "is not one of the options. Please select again.")
def RollAgain(total_ammount_rolled, prompt="Would you like to add another dice roll? "): # Provides option to roll again
    while True: 
        user_input = input(prompt).capitalize()
        if (user_input == "Yes" or user_input == "Y"): # Check if user wants to roll again
            dice = GetDiceToRoll()
            number_of_rolls = GetNumberOfRolls()
            dice_rolled = 0
            while dice_rolled < int(number_of_rolls):
                dice_rolled += 1
                roll = DiceRoll(dice) # Roll the dice
                print("You rolled a: " + f"{roll}")
                total_ammount_rolled += roll # Add the roll to the total amount
            print("You total rolled is: " + f"{total_ammount_rolled}")
            total_ammount_rolled = Modify(total_ammount_rolled)
        else:
            print("Your final total is: " + f"{total_ammount_rolled}")
            return
def RollStats(): # Roll for a new set of stats
    stats = [0, 0, 0, 0, 0, 0]
    for stat in range(len(stats)): # Roll for each stat
        stat_dice_rolled = [0, 0, 0, 0]
        lowest_roll = 7
        for dice in range(len(stat_dice_rolled)): # Roll 4 dice for the stat
            stat_dice_rolled[dice] = DiceRoll("D6")
            if stat_dice_rolled[dice] < lowest_roll: # Get the lowest dice rolled
                lowest_roll = stat_dice_rolled[dice]
        stat_dice_rolled.remove(lowest_roll) # Remove the lowest roll
        stats[stat] = sum(stat_dice_rolled) # Add up the remaining dice and add it to the list of stats
        stats.sort(reverse=True)
    print("Your stats are: \n" + f"{stats}")
    RollStatsAgain()
def RollStatsAgain(prompt="Would you like to roll another set of stats? "): # Provides the option to get another set of stats
    while True:
        user_input = input(prompt)
        if (user_input == "Yes" or user_input == "Y"):
            RollStats()
            return
        elif (user_input == "No" or user_input == "N"):
            print("Thank you for rolling stats!")
            return 
        else:
            print(f"{user_input} is not a valid answer. Please enter a yes or a no")
def NewDiceRoll():
    prompt = "Would you like to start a new dice roll? "
    while True:
        new_dice_role = input(prompt).capitalize()
        if new_dice_role == "Yes" or new_dice_role == "Y":
            total_ammount_rolled = 0 # Reset dice count
            FreeRoll() # Roll until the user is done rolling
        elif new_dice_role == "No" or new_dice_role == "N":
            print("Thank you for rolling!")
            return 
        else:
            print("Please enter either Yes or No")
def Quit():
    prompt = "Would you like to quit the application? "
    while True:
        quit = input(prompt).capitalize()
        if quit == "Yes" or quit == "Y":
            return
        elif quit == "No" or quit == "N":
            Roll()
        else:
            print("Please enter either Yes or No")


#-------------------------------------------------------------------------------------------------------------------------------------------------

# Main
Roll() 
Quit()