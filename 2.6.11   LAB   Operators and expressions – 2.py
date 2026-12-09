hour = int(input("Starting time (hours): "))
mins = int(input("Starting time (minutes): "))
dura = int(input("Event duration (minutes): "))


temp = dura + mins
if temp >= 60 :
    mins =  temp % 60 
    
    hour = hour + (temp // 60) 
    
    if hour >= 24 :
        
        hour %= 24
        
        
        


else :
    mins += dura



    
print(hour ,":", mins)