a = list(map(int, input().split()))

b = list(map(int, input().split()))

c = []
if len(a) > 0 and len(b) > 0:
  for i in a:
    for j in b:
      if i == j:
        c.append(i)
      if i in c:
        c.append(i-i)
print(c)