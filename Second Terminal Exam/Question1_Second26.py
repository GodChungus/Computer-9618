def Initialise():
    input_quantity = int(input("Enter how many numbers you would like to enter: "))
    while input_quantity < 1 or input_quantity > 20:
        input_quantity = int(input("Please enter a number between 1 and 20: "))
    for i in range(input_quantity):
        array_store = int(input("Enter a number: "))
        DataStored.append(array_store)


def BubbleSort():
    for i in range(len(DataStored)):
        for j in range(len(DataStored) - 1):
            if DataStored[j] > DataStored[j + 1]:
                DataStored[j], DataStored[j + 1] = DataStored[j + 1], DataStored[j]


DataStored = []
NumberItems = 0
Initialise()
BubbleSort()
print(DataStored)
