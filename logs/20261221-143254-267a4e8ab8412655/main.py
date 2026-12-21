memo = []
def fun(n):
  for x in range(n):
    for y in range(n):
      if x and y not in memo:
        memo.append(x, y)
        if (x-y)*(x+y) == n:
          return 'YES'
  return 'NO'
        
n = int(input())
print(fun(n))