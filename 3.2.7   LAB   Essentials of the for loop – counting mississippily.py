import time

number = int(input("count down: "))
temp_numb = 1
for i in range(number):
    
    print(f"{temp_numb} Mississippi")
    temp_numb += 1
    
    time.sleep(1)
    
print("Ready or not, here I come!")
    
    