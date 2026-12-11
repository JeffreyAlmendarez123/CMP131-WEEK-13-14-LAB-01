# Student Name:jeff almendarez
# Course: CMP 131
# Weeks: 13 and 14
# Lab: 1
# Assignment: Grocery List Manager
# Date:
12/11

def main():
    # Getting our title
    print("====GROCERY LIST====")

    # Creating a  empty grocery list
    grocery_list = []

    choice = ""

    # using a while loop till the user picks 4
    while choice != "4":
        # Displaying the menu
        print()
        print("1. Add an item")
        print("2. View the list")
        print("3. Remove an item")
        print("4. Exit")

        # aSKING FOR USER CHOICE
        choice = input("Enter your choice (1-4): ")

        #the opertation
        if choice == "1":
            item = input("Enter an item to add: ")
            grocery_list.append(item)
            print(item, "was added to the list.")

        elif choice == "2":
            if len(grocery_list) == 0:
                print("The list is empty.")
            else:
                print("Your grocery list:")
                number = 1
                for item in grocery_list:
                    print(str(number) + ". " + item)
                    number = number + 1

        elif choice == "3":
            if len(grocery_list) == 0:
                print("The list is empty. Nothing to remove.")
            else:
                number = 1
                for item in grocery_list:
                    print(str(number) + ". " + item)
                    number = number + 1

                item_number = input("Enter the number of the item to remove: ")

                #making sur evetyhing correlates
                if item_number.isdigit():
                    item_number = int(item_number)
                    if item_number >= 1 and item_number <= len(grocery_list):
                        removed = grocery_list.pop(item_number - 1)
                        print(removed, "was removed from the list.")
                    else:
                        print("Invalid item number.")
                else:
                    print("Please enter a number.")

        elif choice == "4":
            print("Goodbye!")

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


# Call main() to begin the program
main()