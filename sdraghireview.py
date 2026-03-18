# program review #

name = input("Please enter your name: ")

print("Hello", name)

option = float(input("Enter 1 or 2: "))

if (option == 1):
    print("You chose right")
elif(option == 2):
    print("You chose wrong.")
elif(option > 2 or option < 1): 
    print("Goodbye.")
