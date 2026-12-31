my_list = [1, 34, 9, 22, 12, -1, 0, 100 ]
swapp = True


while swapp:
    swapp = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapp = True
            my_list[i], my_list[i+1] = my_list[i+1], my_list[i] 
        
print(my_list)
        