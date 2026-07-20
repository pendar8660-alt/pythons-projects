from os import system
system("cls")

def bmm(first_num,sec_num):
    i = 2
    javab = 1

    while i<= first_num and i <= sec_num:
        if first_num % i == 0 and sec_num % i == 0 :
            javab *= i
            first_num //= i
            sec_num //= i
        else:
            i += 1
    
    return javab

print(bmm(20,30))

\

# weight = int(input('enter your weight: '))
# height = int(input('enter your height: '))
# height = height / 100
# height_mt = height ** 2
# height_ft = height_mt * 3.28084
# print(f'your height in foot is {height_ft}')
# bmi = weight / height_mt

# if bmi < 18.5 :
#     print('lack of weight')
# elif bmi >= 18.5 and bmi <= 24.9 :
#     print('ideal')
# elif bmi > 25 :
#     print('over weighted')
# else :
#     print('invalid input')