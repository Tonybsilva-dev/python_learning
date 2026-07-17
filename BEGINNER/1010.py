""" FIRST SOLUTION
FIRST_PART = input("")
SECOND_PART = input("")
PARTS = []

for part in FIRST_PART.split():
  PARTS.append(part)
for part in SECOND_PART.split():
  PARTS.append(part)

VALUE_TO_PAY = (int(PARTS[1]) * float(PARTS[2])) + (int(PARTS[4]) * float(PARTS[5]))

print(f"VALOR A PAGAR: R$ {VALUE_TO_PAY:.2f}")
"""

FIRST_PART = input().split() 
SECOND_PART = input().split()

code1, number1, price1 = int(FIRST_PART[0]), int(FIRST_PART[1]), float(FIRST_PART[2])

code2, number2, price2 = int(SECOND_PART[0]), int(SECOND_PART[1]), float(SECOND_PART[2])

VALUE_TO_PAY = (number1 * price1) + (number2 * price2)

print(f"VALOR A PAGAR: R$ {VALUE_TO_PAY:.2f}")