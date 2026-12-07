def swap(a, b):
  a = a + b
  b = a - b
  a = a - b
  return a, b

x, y = map(int, input().split())
x, y = swap(x, y)
print(x, y)