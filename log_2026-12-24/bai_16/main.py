def dieu_kien(x, y):
  if x == y:
    return False
  return True

def check(n):
  if n % 2 == 1 and n > 1:
    return True
  if n % 4 == 0 and n > 4:
    return True
  return False

n = int(input())

print('YES' if check(n) else 'NO')