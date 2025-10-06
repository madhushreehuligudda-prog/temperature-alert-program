temperature = float(input("Enter temperature in celsius: "))
if temperature <= 30:
    status = "Normal"
else:
    status = "Hot"
print(f"Temperature: {temperature}celsius")
print(f"Status:{status}")