import emp

name = input("Enter employee name : ")
basic_salary = float(input("enter employee salary : "))

da = emp.DA(basic_salary)
hra = emp.HRA(basic_salary)
pf = emp.PF(basic_salary)
tax = emp.TAX(basic_salary)

gross = basic_salary + da + hra
net = basic_salary - pf - tax

print(f"employee name :{name}")
print(f"employee gross:{gross}")
print(f"employee PF:{pf}")
print(f"employee net salary:{net}")