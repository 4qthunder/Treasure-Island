treasure_chest = """ 
                    ____...------------...____
               _.-"` //__ ____ __ __  __ \_`"-._
             .'     / /                    \ \     '.
             |=====/======================\=====|
             |____/_/________..____..________\_\____|
                   _/ \_     <_)#\__/#_>     _/ \_   
                    \_________\####/_________/
              |===\!/========================\!/===|
              |   |=|          .---.         |=|   |
              |===||=========/     \========||===|
              |   | |         \() ()/        | |   |
              |===||======{'-.) A (.-'}=====||===|
              | __/ \__     '-.\___/.-'    __/ \__ |
              |==== .'.'^'.'.====|
              |  _\/   __  {.' __  '.} _   _\/  _|
              `""""-""""""""""""""""""""""""""-""""`
"""

print("Welcome to the Treasure Island 🏝️")
print("Your mission is to find the treasure.\n")

path = input("You are at a crossroad. Type Left or Right:\n").lower()

if path == "right":
    print("You fell into a hole. Game over 💀")

elif path == "left":
    print("You came to a lake. There is an island in the middle.\n")
    work = input("Type 'W' to wait for a boat.\nType 'S' to swim across:\n").lower()

    if work == "s":
        print("You were attacked by crocodiles. Game over 🐊")

    elif work == "w":
        door = input("Which door would you like to take? (Red / Blue / Yellow):\n").lower()

        if door == "yellow":
            print("\n🎉 YOU WIN! You found the treasure!\n")
            print(treasure_chest)
        else:
            print("You chose the wrong door. Game over ❌")

    else:
        print("Invalid choice. Game over.")

else:
    print("Invalid direction. Game over.")

