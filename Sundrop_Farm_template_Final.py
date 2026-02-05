from sys import exit as exit_game
# Game variables
game_vars = {
    'day': 1,
    'energy': 10,
    'money': 20,
    'bag': {} #idea to append from seed list, then call from seeds dict. i.e. "LET" : 1
}

seed_list = ['LET', 'POT', 'CAU']
seeds = {
    'LET': {'name': 'Lettuce',
            'price': 2,
            'growth_time': 2,
            'crop_price': 3
            },

    'POT': {'name': 'Potato',
            'price': 3,
            'growth_time': 3,
            'crop_price': 6
            },

    'CAU': {'name': 'Cauliflower',
            'price': 5,
            'growth_time': 6,
            'crop_price': 14
            },
}

farm = [ [None, None, None, None, None],
         [None, None, None, None, None],
         [None, None, 'House', None, None],
         [None, None, None, None, None],
         [None, None, None, None, None] ]

timers = [[None, None, None, None, None],
          [None, None, None, None, None],
          [None, None, "House", None, None],
          [None, None, None, None, None],
          [None, None, None, None, None]]

x = 2 #Coordinates of the player(x-axis)
y = 2 #Coordinates of the player(y-axis)
#-----------------------------------------------------------------------
# in_town(game_vars)
#
#    Shows the menu of Albatross Town and returns the player's choice
#    Players can
#      1) Visit the shop to buy seeds
#      2) Visit the farm to plant seeds and harvest crops
#      3) End the day, resetting Energy to 10 and allowing crops to grow
#
#      9) Save the game to file
#      0) Exit the game (without saving)
#-----------------------------------------------------------------------
def in_town(game_vars):
    show_stats(game_vars)
    print("You are in Albatross Town")
    print("-------------------------")
    print("1) Visit Shop")
    print("2) Visit Farm")
    print("3) End Day")
    print()
    print("9) Save Game")
    print("0) Exit Game")
    print("-------------------------")
    user_input = input("Your choice? ")

    if user_input == "1":
        return 1
    
    elif user_input == "2":
        return 2

    elif user_input == "3":
        return 3

    elif user_input == "9":
        return 9  
    
    elif user_input == "0":
        return 0

    else:
        print("Invalid option, try again")


#----------------------------------------------------------------------
# in_shop(game_vars)
#
#    Shows the menu of the seed shop, and allows players to buy seeds
#    Seeds can be bought if player has enough money
#    Ends when player selects to leave the shop
#----------------------------------------------------------------------
def in_shop(game_vars):
    shopping = True
    print("Welcome to Pierce's Seed Shop!")
    while shopping:
        show_stats(game_vars)
        print("What do you wish to buy?")
        print("{:17}{:8}{:15}{:10}".format("Seed","Price", "Days to Grow", "Crop Price"))
        print("--------------------------------------------------")
        for index, name in enumerate(seed_list, 1):
            print(f" {index}) {seeds[name]["name"]:15}{seeds[name]["price"]:<11}{seeds[name]["growth_time"]:<14}{seeds[name]["crop_price"]}")
        print("\n 0) Leave")
        print("--------------------------------------------------")

        user_shop_choice = input("Your choice? ")

        if user_shop_choice == "1":
            print(f"You have ${game_vars["money"]}")
            seed_list_index = seed_list.index("LET")
            seed_key = seed_list[seed_list_index]
            user_purchase_quantity = input("How many do you wish to buy? ")

            try:
                user_purchase_quantity = int(user_purchase_quantity)
                if user_purchase_quantity > 0 and game_vars["money"] >= user_purchase_quantity * seeds[seed_key]["price"]:
                    game_vars["money"] -= user_purchase_quantity * seeds[seed_key]["price"]
                    print("You bought {} {} seed(s)".format(user_purchase_quantity, seeds[seed_key]["name"]))
                    if seed_key not in game_vars["bag"]:
                        game_vars["bag"][seed_key] = user_purchase_quantity
                    else:
                        game_vars["bag"][seed_key] += user_purchase_quantity
                        
                elif game_vars["money"] < int(user_purchase_quantity) * seeds[seed_key]["price"]:
                    print("You can't afford that!")
                    
                elif user_purchase_quantity < 0:
                    print("How are you supposed to buy NEGATIVE seeds??")

            except ValueError:
                print("Invalid input, try again.")

        elif user_shop_choice == "2":
            print(f"You have ${game_vars["money"]}")
            seed_list_index = seed_list.index("POT")
            seed_key = seed_list[seed_list_index]
            user_purchase_quantity = input("How many do you wish to buy? ")

            try:
                user_purchase_quantity = int(user_purchase_quantity)
                if user_purchase_quantity > 0 and game_vars["money"] >= user_purchase_quantity * seeds[seed_key]["price"]:
                    game_vars["money"] -= user_purchase_quantity * seeds[seed_key]["price"]
                    print("You bought {} {} seed(s)".format(user_purchase_quantity, seeds[seed_key]["name"]))
                    if seed_key not in game_vars["bag"]:
                        game_vars["bag"][seed_key] = user_purchase_quantity
                    else:
                        game_vars["bag"][seed_key] += user_purchase_quantity
                        
                elif game_vars["money"] < int(user_purchase_quantity) * seeds[seed_key]["price"]:
                    print("You can't afford that!")
                    
                elif user_purchase_quantity < 0:
                    print("How are you supposed to buy NEGATIVE seeds??")

            except ValueError:
                print("Invalid input, try again.")
            
        elif user_shop_choice == "3":
            print(f"You have ${game_vars["money"]}")
            seed_list_index = seed_list.index("CAU")
            seed_key = seed_list[seed_list_index]
            user_purchase_quantity = input("How many do you wish to buy? ")

            try:
                user_purchase_quantity = int(user_purchase_quantity)
                if user_purchase_quantity > 0 and game_vars["money"] >= user_purchase_quantity * seeds[seed_key]["price"]:
                    game_vars["money"] -= user_purchase_quantity * seeds[seed_key]["price"]
                    print("You bought {} {} seed(s)".format(user_purchase_quantity, seeds[seed_key]["name"]))
                    if seed_key not in game_vars["bag"]:
                        game_vars["bag"][seed_key] = user_purchase_quantity
                    else:
                        game_vars["bag"][seed_key] += user_purchase_quantity
                        
                elif game_vars["money"] < int(user_purchase_quantity) * seeds[seed_key]["price"]:
                    print("You can't afford that!")
                    
                elif user_purchase_quantity < 0:
                    print("How are you supposed to buy NEGATIVE seeds??")

            except ValueError:
                print("Invalid input, try again.")

        elif user_shop_choice == "0":
            print("Leaving shop...")
            shopping = False

        else:
            print("Invalid input, try again.")


#----------------------------------------------------------------------
# draw_farm(farm, farmer_row, farmer_col)
#
#    Draws the farm
#    Each space on the farm has 3 rows:
#      TOP ROW:
#        - If a seed is planted there, shows the crop's abbreviation
#        - If it is the house at (2,2), shows 'HSE'
#        - Blank otherwise
#      MIDDLE ROW:
#        - If the player is there, shows X
#        - Blank otherwise
#      BOTTOM ROW:
#        - If a seed is planted there, shows the number of turns before
#          it can be harvested
#        - Blank otherwise
#----------------------------------------------------------------------
def draw_farm(farm, farmer_row, farmer_col, timers):
    farm[2][2] = "HSE"
    for i in range(len(farm)):

        print("+-----" * len(farm), end = "+\n")
        print("|", end = "")

        for j in range(len(farm[i])):
            print("{:^5}".format(" " if farm[i][j] == None else farm[i][j]), end = "|")
        print()
        print("|", end = "")

        for j in range(len(farm[i])):
            print("{:^5}".format("X" if (i == farmer_row and j == farmer_col) else " "), end = "|")
        print()
        print("|", end = "")

        for j in range(len(farm[i])):
            print("{:^5}".format(" " if timers[i][j] == None or timers[i][j] == "House" else timers[i][j]), end = "|") #Work on the pass part.
        print()

    print("+-----" * len(farm), end = "+\n")
        

#----------------------------------------------------------------------
# in_farm(game_vars, farm)
#
#    Handles the actions on the farm. Player starts at (2,2), at the
#      farmhouse.
#
#    Possible actions:
#    W, A, S, D - Moves the player
#      - Will show error message if attempting to move off the edge
#      - If move is successful, Energy is reduced by 1
#
#    P - Plant a crop
#      - Option will only appear if on an empty space
#      - Shows error message if there are no seeds in the bag
#      - If successful, Energy is reduced by 1
#
#    H - Harvests a crop
#      - Option will only appear if crop can be harvested, i.e., turns
#        left to grow is 0
#      - Option shows the money gained after harvesting
#      - If successful, Energy is reduced by 1
#
#    R - Return to town
#      - Does not cost energy
#----------------------------------------------------------------------
# i = y, j = x
def in_farm(game_vars, farm):
    global x, y  # Ensure global variables x and y are updated
    player_coordinates  = [x, y]
    print(f"Energy:{game_vars['energy']}")
    print("[WASD] Move")

    if farm[x][y] == None and farm[x][y] != "House":
        print("P)lant seed")

    if farm[x][y] is not None and timers[x][y] == 0:
        print(f"H)arvest {seeds[farm[x][y]]["name"]} for ${seeds[farm[x][y]]['crop_price']}")

    print("R)eturn to Town")

    user_choice = input("Your choice? ")

    if game_vars["energy"] == 0 and user_choice.upper() != "R":
        print("You're too tired. You should get back to town.")

    elif user_choice.upper() == "R":
        print("Returning to town...")
        return player_coordinates, True
    else:
        if user_choice.upper() == "W":  
            if player_coordinates[0] > 0:
                player_coordinates[0] -= 1
                game_vars["energy"] -= 1
            else:
                print("Sorry, you can't move up.")

        elif user_choice.upper() == "A":
            if player_coordinates[1] > 0: 
                player_coordinates[1] -= 1
                game_vars["energy"] -= 1
            else:
                print("Sorry, you can't move left")
        
        elif user_choice.upper() == "S":
            if player_coordinates[0] < len(farm) - 1:
                player_coordinates[0] += 1
                game_vars["energy"] -= 1
            else:
                print("Sorry, you can't move down")

        elif user_choice.upper() == "D":
            if player_coordinates[1] < len(farm) - 1:
                player_coordinates[1] += 1
                game_vars["energy"] -= 1
            else:
                print("Sorry, you can't move right.")

        elif user_choice.upper() == "P":
            if farm[x][y] != None and farm[x][y] != "House":
                print("You can't plant here!")

            elif len(game_vars["bag"]) == 0:
                print("Error: You have ZERO seeds.")

            else:
                print("-----------------------------------------------------")
                print("    {:<18}{:<14}{:<12}{:<5}".format("Seed", "Days to Grow", "Crop Price", "Available"))
                for index, key in enumerate(game_vars["bag"].keys(),1):
                    print(" {:<3}{:<21}{:<13}{:<12}{:<4}".format(str(index) + ")", seeds[key]["name"], seeds[key]["growth_time"], seeds[key]["crop_price"], game_vars["bag"][key]))
                print("-----------------------------------------------------")
                user_seed_choice = input("What do you wish to plant? ")
                try:
                    user_seed_choice = int(user_seed_choice)
                    if user_seed_choice < 0:
                        print("Enter a number greater than 0.")
                    elif user_seed_choice in range(1, len(game_vars["bag"]) + 1): 
                        seed_key = list(game_vars["bag"].keys())[user_seed_choice - 1]

                        if game_vars["bag"][seed_key] > 0:
                            farm[x][y] = seed_key
                            timers[x][y] = seeds[seed_key]["growth_time"]
                            game_vars["bag"][seed_key] -= 1
                            game_vars["energy"] -= 1
                            if game_vars["bag"][seed_key] == 0:
                                del game_vars["bag"][seed_key]
                        else:
                            print("You don't have that.")

                except ValueError:
                    print("Invalid input, try again.")

        elif user_choice.upper() == "H":
            if timers[x][y] == 0 and farm[x][y] is not None:
                print(f"You harvest the {seeds[farm[x][y]]["name"]} and sold it for ${seeds[farm[x][y]]['crop_price']} ")
                game_vars["money"] += seeds[farm[x][y]]['crop_price']
                farm[x][y] = None
                timers[x][y] = None
                game_vars["energy"] -= 1
            else:
                print("Invalid option entered.")

        else:
            print("Invalid Option entered. Try again.")
    
    return player_coordinates, False


#----------------------------------------------------------------------
# show_stats(game_vars)
#
#    Displays the following statistics:
#      - Day
#      - Energy
#      - Money
#      - Contents of Seed Bag
#----------------------------------------------------------------------
def show_stats(game_vars):
    print("+--------------------------------------------------+")
    print("| Day {:<11} Energy: {:<11} Money: ${:<4} |".format(game_vars["day"], game_vars["energy"], game_vars["money"]))

    if len(game_vars["bag"]) == 0:
        print("| {:48} |".format("You have no seeds."))
    else:
        print("| {:48} |".format("Your seeds: "))
        for key, quantity in game_vars["bag"].items():
            print("|   {:17}{:<30}|".format(seeds[key]["name"] + ":", quantity))
    print("+--------------------------------------------------+")

#----------------------------------------------------------------------
# end_day(game_vars)
#
#    Ends the day
#      - The day number increases by 1
#      - Energy is reset to 10
#      - Every planted crop has their growth time reduced by 1, to a
#        minimum of 0
#----------------------------------------------------------------------
def end_day(game_vars):
    global x, y
    x = 2
    y = 2
    if game_vars["day"] < 20:
        game_vars["day"] += 1
        game_vars["energy"] = 10

        for i in range(len(timers)):
            for j in range(len(timers[i])):
                if timers[i][j] != None and timers[i][j] != "House":
                    if timers[i][j] > 0:
                        timers[i][j] -= 1
                    else:
                        pass
        print("It's a new day!")
    
    elif game_vars["day"] == 20:
        if game_vars["money"] >= 100:
            print(f"You have ${game_vars["money"]} after 20 days.")
            print(f"You paid off your debt of $100 and made a profit of ${(game_vars["money"] - 100)}")
            print("You win!")

        elif game_vars["money"] < 100:
            print(f"You have ${game_vars["money"]} after 20 days.")
            print(f"You did not manage to pay off your debt of 100 dollars. You were missing ${(100 - game_vars["money"])}")
            print("You lose :(")


        


#----------------------------------------------------------------------
# save_game(game_vars, farm)
#
#    Saves the game into the file "savegame.txt"
#----------------------------------------------------------------------
def save_game(game_vars, farm, timers): 
    file_name = "savegame.txt"
    with open(file_name, "w") as file:
        file.write(str(game_vars) + "\n")
        file.write(str(farm) + "\n")
        file.write(str(timers) + "\n")
    print("Saved sucessfully!")
    

#----------------------------------------------------------------------
# load_game(game_vars, farm)
#
#    Loads the saved game by reading the file "savegame.txt"
#----------------------------------------------------------------------
def load_game():
    global game_vars, farm, timers
    file_name = "savegame.txt"
    with open(file_name, "r") as file:
        game_vars = eval(file.readline().strip())
        farm = eval(file.readline().strip())
        timers = eval(file.readline().strip())
    return game_vars, farm, timers
#----------------------------------------------------------------------
# display_main_menu()
#
#    Prints out the main menu.
#----------------------------------------------------------------------
def display_main_menu():
    print("----------------------------------------------------------")
    print("Welcome to Sundrop Farm!")
    print()
    print("You took out a loan to buy a small farm in Albatross Town.")
    print("You have 30 days to pay off your debt of $100.")
    print("You might even be able to make a little profit.")
    print("How successful will you be?")
    print("----------------------------------------------------------")
    print("1) Start a new game")
    print("2) Load your saved game")
    print("0) Exit Game")

#----------------------------------------------------------------------
#    Main Game Loop
#----------------------------------------------------------------------

def main_game_loop():
    global x, y, game_vars, farm, timers
    state = True
    while state:
        display_main_menu()
        user_main_choice = input("Your choice? ")
        if user_main_choice == "1":
            game_running = True
            while game_running:
                user_option = in_town(game_vars)
               
                if user_option == 1:
                    in_shop(game_vars)

                elif user_option == 2:
                    farming = True
                    while farming:
                        draw_farm(farm, x, y, timers)
                        (x, y), return_to_town = in_farm(game_vars, farm)
                        if return_to_town:
                            farming = False

                elif user_option == 3:
                    if game_vars['day'] == 20:
                        end_day(game_vars)
                        game_running = False
                        state = False
                    else:
                        end_day(game_vars)
                       
                elif user_option == 9:
                    save_game(game_vars, farm, timers)

                elif user_option == 0:
                    print("Good Bye!")
                    game_running = False
                    state = False

        elif user_main_choice == "2":
            try:
                game_vars, farm, timers = load_game()
                game_running = True
                while game_running:
                    user_option = in_town(game_vars)
                   
                    if user_option == 1:
                        in_shop(game_vars)

                    elif user_option == 2:
                        farming = True
                        while farming:
                            draw_farm(farm, x, y, timers)
                            (x, y), return_to_town = in_farm(game_vars, farm)
                            if return_to_town:
                                farming = False

                    elif user_option == 3:
                        if game_vars['day'] == 20:
                            end_day(game_vars)
                            game_running = False
                            state = False
                        else:
                            end_day(game_vars)

                    elif user_option == 9:
                        save_game(game_vars, farm, timers)

                    elif user_option == 0:
                        print("Good bye!")
                        game_running = False
                        state = False

            except FileNotFoundError:
                print("You don't seem to have a save file!")

        elif user_main_choice == "0":
            print("Good bye!")
            exit_game()
       
        else:
            print("Invalid input, try again.")

if __name__ == "__main__":
    main_game_loop()