weight = float(input("Enter your weight : "))
height = float(input("Enter your height : "))
#variable 
bmi = weight / (height )
#underweight
print("Your BMI is:",bmi)
if bmi < 18.5:
    print("Underweight")
    #normalweight
elif bmi < 25:
    print("Normal weight")
    #overweight
elif bmi < 30:
    print("Overweight")
else:
    print("Obesity")