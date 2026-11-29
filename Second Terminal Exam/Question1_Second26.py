def Initialise():
    input_quantity = int(input("Enter how many numbers you would like to enter: "))
    while 1 > input_quantity > 20:
        input_quantity = int(input("Please enter a number between 1 and 20: "))
    for i in range(input_quantity):
        array_store = int(input("Enter a number: "))
        DataStored.append(array_store)


DataStored = []
NumberItems = 0
