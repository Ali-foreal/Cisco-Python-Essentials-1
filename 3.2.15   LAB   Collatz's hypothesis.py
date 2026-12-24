c0 = int(input("say a number: "))
counter = 0


while c0 <=0:
    c0=int(input("nah, say another number: "))
    

while c0 != 1:
    if c0 % 2 == 0:
        c0 //= 2
    else:
        c0 = ( c0 * 3 ) + 1
    
    counter += 1
    print(c0)

print(f"steps = {counter}")
