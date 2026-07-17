value_one, value_two, value_three = input("").split()

value_one = float(value_one)
value_two = float(value_two)
value_three = float(value_three)

AREA_TRIANGLE = (value_one * value_three) / 2
AREA_CIRCLE = 3.14159 * (value_three ** 2)
AREA_TRAPEZIO = ((value_one + value_two) * value_three) / 2
AREA_SQUARE = value_two * value_two
AREA_RETANGLE = value_one * value_two

print(f"TRIANGULO: {AREA_TRIANGLE:.3f}")
print(f"CIRCULO: {AREA_CIRCLE:.3f}")
print(f"TRAPEZIO: {AREA_TRAPEZIO:.3f}")
print(f"QUADRADO: {AREA_SQUARE:.3f}")
print(f"RETANGULO: {AREA_RETANGLE:.3f}")