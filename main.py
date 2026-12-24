print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

choice = input("Do you want to go Left or Right? ")
if choice == "Right":
    print("You have fallen into a hole, Game Over!")
if choice == "Left":
    choice = input("Swim or Wait? ")
    if choice == "Swim":
        print("Attacked by trout. Game Over!")
    if choice == "Wait":
        choice = input("Which door will you enter: Red, Blue or Yellow?")
        if choice == "Red":
            print("Burnt by fire. Game over!")
        elif choice == "Blue":
            print("Eaten by beasts. Game over!")
        elif choice == "Yellow":
            print("You win!")

