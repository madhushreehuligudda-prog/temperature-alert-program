temperature = float(input("Enter temperature in celsius: "))
if temperature <= 30:
    status = "Normal"
else:
    status = "Hot"
fahrenheit = (temperature * 9/5) + 32
print(f"Temperature: {temperature}celsius")
print(f"Status: {status}")
print(f"Temperature in Fahrenheit: {fahrenheit}°F")