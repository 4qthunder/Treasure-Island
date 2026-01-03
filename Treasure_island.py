#THis is codes for a fun "Tresure island"

print("Welcome tot hte treasure island.\n Your mission is to find the treasure\n")

path= input("You are at a crossroad. Type Left or right.\n")

if path == "R":
    print("You fell into a hole.Game over.")

elif path == "L":
    print("You have came to a lake. There is an island in the middle of the lake.\n")
    work = str(input("Type 'W'to wait for a boat.\n Type 'S' to swim across."))

    if work == "W":
        door = input("Which door would you like to take?")

        if door == "Yellow":
            print("You win. You have got the treasure.")
        else:
            print("YOu lose! ")

else:
    print("You didn't press the right keyword.The game is over.")

