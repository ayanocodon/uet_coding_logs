memo = {}
def fib(n):
  if n == 1:
    return "1 2"
  if n == 0:
    return "Nhap so nguyen duong"
  if n not in memo:
    memo[n] = fib(n-1)+fib(n-2)
  return memo[n]

n = int(input())
print(fib(n))

  
  