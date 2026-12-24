def close_num(n, m):
  a = 0
  b = 0

  for i in range(1, n):
    if n % i == 0:
      a += i
  for j in range(1, m):
    if m % j == 0:
      b += j

  if a == m and b == n:
    return 'true'
  
  return 'false'

n, m = map(int, input().split())

print(close_num(n, m))