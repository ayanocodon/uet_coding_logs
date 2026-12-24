def is_prime(n):
  if n < 2:
    return False
  for i in range (2, int((n**0.5)+1)):
    if n % i == 0:
      return False
  return True

n = int(input())
check = 0
for j in range(1, n-1):
  if n % j == 0 and not is_prime(j):
    check += 1

print(check)