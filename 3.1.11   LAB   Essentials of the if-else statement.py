yearly_income = float(input("salery: "))

if yearly_income <= 85528 :
    x = (yearly_income * 18 / 100)
    tax = x - 556.2
    
elif yearly_income > 85528:
    z = (yearly_income - 85528)
    y = z * 32 / 100
    tax = 14839 + y
    

    
tax = round(tax, 0)

if yearly_income <= 0:
    tax = 0.0


print(tax)