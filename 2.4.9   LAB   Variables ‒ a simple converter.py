
your_expetation = input("1. m to km / 2. km to m: " )

while your_expetation != "1" and your_expetation != "2":
    print("wrong choice , try again please.")
    
    your_expetation = input("1. m to km / 2. km to m: " )
 

if your_expetation == "1":
    miles = float(input("miles: "))
    answer = round(miles * 1.61)
    print(f"{miles} miles is {answer}km")
    
elif your_expetation == "2" :
    kilometers = float(input("kilometers: "))
    answer = round(kilometers / 1.61)
    print(f"{kilometers} km is {answer} miles")
    
