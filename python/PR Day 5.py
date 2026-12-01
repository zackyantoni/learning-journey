# mengkonversi fahrenheit ke kelvin dan mengkonversi kelvin ke fahrenheit

# fahrentheit ke kelvin

fahrenheit = float(input("Masukkan temperatur fahrenheit :"))
celcius = ((5/9) * fahrenheit) - 32
kelvin = celcius + 273
print("Suhu dalam kelvin :",kelvin)

# kelvin ke fahrenheit

kelvin = float(input("Masukkan suhu dalam kelvin :"))
celcius = kelvin - 273
fahrenheit = ((9/5) * celcius) + (32)
print("Suhu dalam fahrenheit :",fahrenheit)
