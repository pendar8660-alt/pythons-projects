def skyline(*args):
    if len(args) == 0 :
        return 0
    return max(args)

buildins = list(map(int,input().split()))

print(skyline(*buildins))

