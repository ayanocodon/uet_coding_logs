def classifyNumber(n):
  check = 0
  for i in range(1, n):
    if n % i == 0:
      check += i
  return check

n = int(input())
print(classifyNumber(n))