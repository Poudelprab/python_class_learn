weight = float (input("Enter your weight in Kg: "))
height = float (input("Enter your height in meters: "))
BMI =  weight/ height**2

if BMI <18.5:
   print ( f" your BMI score: {BMI:.2f} shows You are underweight ")

if  18.5<= BMI <24.9:
        print(f"your  BMI SCORE: {BMI:.2f} shows your weight is normal")

if 24.9 <= BMI < 29.9:
         print(f" Your BMI score:{BMI:.2f} indicates you are over weight")

if BMI >= 30:
  print(f" Your BMI score:{BMI:.2F} shows you are obese")
