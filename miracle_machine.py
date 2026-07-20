n = int(input())

while n >= 2 and n <= 1000 :
    print(n)
    if n % 2 == 0 :
        n = n // 2
    else:
        n = n * 3 + 1

print(1)
