n = int(input("Enter number: "))

if n % 2 == 0:
    print("Even")
else:
    print("Odd")
  a, b, c = 10, 25, 15

if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)
  n = int(input("Enter number: "))

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")
  n = 5

for i in range(1, 11):
    print(n, "x", i, "=", n * i)
  n = 5
fact = 1

for i in range(1, n + 1):
    fact *= i

print("Factorial:", fact)
