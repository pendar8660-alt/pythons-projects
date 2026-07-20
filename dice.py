import random 
import matplotlib.pyplot as plt

n = 10000

res = []

for _ in range(n):
    dice = random.randint(1,6)
    res.append(dice)

counts = [0] * 6

for num in res :
    counts[num - 1] += 1

for i in range(6):
    print(f"{i+1} : {counts[i]}")

face = [1,2,3,4,5,6]

plt.bar(face, counts)
plt.xlabel("face of dice")
plt.ylabel("count")
plt.title("dice roll sim")

plt.show()
