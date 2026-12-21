a = float(input())
b = float(input())

if b == 0:
  if a == 0:
    print('Vo so nghiem')
  print('Vo nghiem')
else:
  x = -b/a

print(f'{x:.2f}')