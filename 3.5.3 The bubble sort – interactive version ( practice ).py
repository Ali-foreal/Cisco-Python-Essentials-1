my_list = []
val_number = int(input("how many numbers you want inside your list: "))
swapp =  True

for j in range(val_number):
    value = input("ebter an element: ")
    my_list.append(value)
    

while swapp:
    swapp = False
    for i in range(len(my_list)-1):
       if my_list[i] > my_list[i + 1] :
           swapp = True
           
           my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]
           
print("\nSorted")
print(my_list)

