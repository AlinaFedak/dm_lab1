# (x ≡ (¬(y∧z)))<->(x<->(y∧z))
print("(x ≡ (¬(y∧z)))<->(x<->(y∧z))")

x_first = input("Введіть x:")
while x_first != "0" and x_first!= "1":
    print("Введіть, будь ласка, 1 або 0")
    x_first = input("Введіть x:")
x = int(x_first)

y_first = input("Введіть y:")
while y_first != "0" and y_first != "1":
    print("Введіть, будь ласка, 1 або 0")
    y_first = input("Введіть y:")
y = int(y_first)

z_first = input("Введіть z:")
while z_first != "0" and z_first != "1":
    print("Введіть, будь ласка, 1 або 0")
    z_first = input("Введіть z:")
z = int(z_first)

if y==1 and z==1:
    step1 = 1
    step2 = 0
else:
    step1 = 0
    step2 = 1

if x==step2:
    step3 = 1
else:
    step3 = 0

if x==step1:
    step5 = 1
else:
    step5 = 0

if step3 == step5:
    step6 = 1
else:
    step6 = 0

print("1. y∧z:", step1)
print("2. ¬(y∧z):", step2)
print("3. x≡(¬(y∧z)):", step3)
print("4. y∧z:", step1)
print("5. x≡(y∧z):", step5)
print("6. (x≡(¬(y∧z)))≡(x≡(y∧z)):", step6)