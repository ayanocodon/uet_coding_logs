d = {'positives': 0,'negatives': 0, 'zeros': 0}
a = list(map(int, input().split()))

for i in range(len(d)):
  if a[i] > 0:
    d['positives'] += 1
  elif a[i] < 0:
    d['negatives'] += 1
  else:
    d['zeros'] += 1

print(d)