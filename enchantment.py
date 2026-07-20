n = int(input())

if n % 3 == 0 and n % 5 == 0:
    print("epic")
elif n % 3 == 0 :
    print("magical")
elif n % 5 == 0 :
    print("cursed")

else:
    print("normal")