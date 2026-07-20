def sum_numbers(*args):
    return sum(args)

numbers = list(map(int,input().split()))


print(sum_numbers(*numbers))  