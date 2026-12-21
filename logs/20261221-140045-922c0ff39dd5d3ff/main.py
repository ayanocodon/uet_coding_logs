def classifyNumber(n):
  check = 0
  for i in range(1, n):
    if n % i == 0:
      check += i
   if check == n:
     return 0
   elif check < n:
     return -1
   else:
     return 1

n = int(input())
print(classifyNumber(n))