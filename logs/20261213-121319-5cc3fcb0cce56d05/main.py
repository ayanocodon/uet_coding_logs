a = list(map(int, input().split()))

b = list(map(int, input().split()))

c = []
d = []
if len(a) > 0 and len(b) > 0:
  for i in a:
    if i in b and i not in c:
      c.append(i)
else:
  print(d)
print(c)