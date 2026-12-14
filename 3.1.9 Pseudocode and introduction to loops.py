# this code is an example in 3.1.9 Pseudocode and introduction to loops of cisco networking academy python curse that made me thinking
# this is the line : But what happens if we ask you to write a program that finds the largest of two hundred numbers? Can you imagine the code?




import random

x = [random.randint(-100000, 100000)for y in range(0, 1001)]

max_number = x[0]

for i in x:
    if max_number < i:
        max_number = i
        
print(max_number)