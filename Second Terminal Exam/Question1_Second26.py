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


def BinarySearch(DataToFind):
    first, last = 0, len(DataStored) - 1
    while first <= last:
        mid = (first + last) // 2
        if DataStored[mid] == DataToFind:
            return mid
        elif DataStored[mid] > DataToFind:
            last = mid - 1
        else:
            first = mid + 1
    return -1


DataStored = []
NumberItems = 0

Initialise()
BubbleSort()

print(DataStored)

binary_value = int(input("Enter a value to search for: "))
print(BinarySearch(binary_value))
