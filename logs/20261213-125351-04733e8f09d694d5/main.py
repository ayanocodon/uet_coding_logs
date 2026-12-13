a = list(map(int, input().split()))

for i in a:
  if a[i]<a[i+1]:
    print('Tang')
  elif a[i]>a[i+1]:
    print('Giam')
  else:
    print('Vo danh')