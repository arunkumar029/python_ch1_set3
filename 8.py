basic = 58750

hra = basic * 22 / 100
da = basic * 15 / 100
tax = 2500

gross = basic + hra + da
net = gross - tax

print(f"Basic Salary      : ₹{basic}")
print(f"HRA               : ₹{hra}")
print(f"DA                : ₹{da}")
print(f"Gross Salary      : ₹{gross}")
print(f"Professional Tax  : ₹{tax}")
print(f"Net Salary        : ₹{net:.2f}")

print("Data Type:", type(net))
print("Rounded Net Salary:", round(net, 2))