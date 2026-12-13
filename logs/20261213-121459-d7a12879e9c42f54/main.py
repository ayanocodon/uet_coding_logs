a = list(map(int, input().split()))

b = list(map(int, input().split()))

c = []
if len(a) == 0 or len(b) == 0:
  print(c)
for i in a:
  if i in b and i not in c:
    c.append(i)

print(c)