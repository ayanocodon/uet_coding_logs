def classifyNumber(n):
  a = 0
  for i in range(1, n):
    if n % i == 0:
      a += i
  if a == n:
    return 0
  elif a < n:
    return -1
  else:
    return 1

n = int(input())
print(classifyNumber(n))