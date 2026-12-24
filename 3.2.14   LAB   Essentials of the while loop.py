
block = int(input("Enter the number of blocks: "))

layer = 0


if block <=0 :
    print(f"its not posible to make a pyramid with {block} blocks")
else:
    
    while block > 0 :
        block -= layer 
        layer += 1
        
        if layer > block:
            layer -= 1

    print(f"The height of the pyramid: {layer}")