#qua kho' :(
def fun(n):
  if n == 4:
    return 'YES'
  for x in range(n):
    for y in range(n):
      if (x-y)*(x+y) == n:
        return 'YES'
  return 'NO'
        
n = int(input())
print(fun(n))