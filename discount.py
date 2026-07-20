price = int(input())

if price > 50000 :
    price = price * 0.8
elif price >= 20000:
    price = price * 0.9

print(int(price))