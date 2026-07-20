def pick_evens(*args):
    lst = []

    for i in args:
        if i % 2 == 0 :
            lst.append(i)

    return lst

nums = list(map(int, input("Enter numbers: ").split()))

print(pick_evens(*nums))