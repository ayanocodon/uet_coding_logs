A = int(input())
a, b = 1, 1
check = 1
while A >= b:
  a, b = b, a+b
  check += 1
else:
  if a==A:
    print(a,check)

