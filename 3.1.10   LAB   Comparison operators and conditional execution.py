plant_name = None

x = "Spathiphyllum"



while plant_name != x:
    plant_name = input("your plant of choice: ")
    
    if plant_name == "spathiphyllum":
        print("No, I want a big Spathiphyllum!")
        
    elif plant_name == "Spathiphyllum" :
        print("Yes - Spathiphyllum is the best plant ever!")
        
    else:
        print(f"Spathiphyllum! Not{plant_name} !")
