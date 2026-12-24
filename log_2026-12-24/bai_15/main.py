def hop_so(x):
  if x < 4:
    return False
  for i in range(2, x):
    return True
  return False

def so_banh(n):
  for x in range(4, n):
    y = n - x
    if hop_so(x) and hop_so(y):
      return True

  return False
n = int(input())
if so_banh(n):
  print("YES")
else:
  print("NO")