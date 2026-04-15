weight=float(input("enter you weight is kg:"))
height=float(input("enter you height is meter:"))
bmi=weight/ (height**2)
print("Your bim is :",round(bmi,2))
if bmi < 18.5 :
    print("underweight")
elif bmi < 25 :
    print("normal")
elif bmi < 30 :
    print("overweight")
else:
    print("obese")