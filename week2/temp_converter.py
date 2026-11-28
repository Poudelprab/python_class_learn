temp= input("Enter the temperature: ")


if temp.startswith("C"):
    celsius = float(temp[1:])
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius:.2f}C is equal to {fahrenheit:.2f}F")

elif temp.startswith("F"):
    fahrenheit=float(temp[1:])
    celsius= (fahrenheit-32) *5/9
    print(f"{fahrenheit:.2f} F is equal to {celsius:.2f}F") 

else:
    print("Invalid Input. Please enter the temperature with the correct 'C' or 'F' prefix.")