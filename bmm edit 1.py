def bmm(a, b):
    
    while a%b != 0: 
        print(b,"%",a,"=",a%b)
        
        a, b = b , a%b
    
    print(a,"%",b,"=", a%b)

    return f"bmm = {b}"
    
x = 12
y = 18

print(bmm(x,y))


    