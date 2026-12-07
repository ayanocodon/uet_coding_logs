def is_perfect_number(x):
  s = 0
  if x <= 1:
    return False
  for i in range(1, x):
    if x % i == 0:
      s += i

  return s == x
    
x = int(input())
print(is_perfect_number(x))