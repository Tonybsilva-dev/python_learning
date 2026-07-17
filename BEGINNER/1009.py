EMPLOYEE = input("")
SALARY = float(input(""))
SELLS = float(input(""))
COMMISSION = 15 / 100

BONUS = SELLS * COMMISSION

TOTAL = SALARY + BONUS

print(f"TOTAL = R$ {TOTAL:.2f}")