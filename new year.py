file = open("number.txt" , "r")

numbers = file.readlines()

file.close()

message = "happy new year"

for number in numbers :
    number = number.strip()

    print(number , message)