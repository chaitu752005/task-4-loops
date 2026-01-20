# loop_tasks.py
# Demonstration of loops in Python

print("1) For loop: Numbers from 1 to 100")
for i in range(1, 101):
    print(i, end=" ")

print("\n\n2) While loop: Countdown")
count = 5
while count > 0:
    print(count)
    count -= 1
print("Go!")

print("\n3) Break and Continue example")
for i in range(1, 11):
    if i == 5:
        print("Breaking at", i)
        break
    if i == 3:
        continue
    print(i)

print("\n4) Iterating over string")
name = "Python"
for ch in name:
    print(ch)

print("\n5) Multiplication Table")
num = 5
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

print("\n6) Range with step (Even numbers)")
for i in range(2, 21, 2):
    print(i, end=" ")

print("\n\n7) Loop with condition")
for i in range(1, 21):
    if i % 2 == 0:
        print(i, "is even")