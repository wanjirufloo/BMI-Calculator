name = input ("Enter your name: ")
weight = int(input("Enter your weight in lb: "))
height = int(input("Enter your height in inches: "))

BMI = (weight * 703) / (height * height)
print(BMI)

if BMI>0:
    if BMI<18.5:
        print(name + ", you are underweight")
    elif BMI<=24.9:
        print(name + ", you are of normal weight")
    elif BMI<29.9:
        print(name + ", you are overweight")
    elif BMI<34.5:
        print(name + ", you are obese")
    elif BMI<39.9:
        print(name + ", you are severely obese")
    elif BMI>40:
        print(name + ", you are morbidly obese")
    else:
        print("Enter valid input")
