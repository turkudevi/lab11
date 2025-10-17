# Lexo temperaturën në Celsius dhe kthe në Fahrenheit
celsius = float(input("Celsius: "))
fahrenheit = celsius * 9 / 5 + 32

# Lexo gjatësinë në cm dhe kthe në metra
cm = float(input("Cm: "))
metra = cm / 100

# Shfaq rezultatet me etiketë dhe rrethim në 2 shifra
print(f"Fahrenheit: {fahrenheit:.1f}")
print(f"Metra: {metra:.2f}")
