hat_list = [1, 2, 3, 4, 5]

#step 1 : write a line of code that prompts the user to replace the middle number in the list with an integer number entered by the user

# middel number is 3 (hat_list[2])

print("length of the list" , len(hat_list))

hat_list[2] = int(input("new element: "))

print(f"new list : {hat_list}")

# step 2 write a line of code that removes the last element from the list



del hat_list[-1]

print(f"new list : {hat_list}")

# step 3 write a line of code that prints the length of the existing list (Step 3).

print("length of the existing list" , len(hat_list))