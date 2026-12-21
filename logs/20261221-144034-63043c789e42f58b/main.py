a = float(input())
b = float(input())

if a == 0 and b == 0:
  print('Vo so nghiem')
elif a == 0 and b != 0:
  print('Vo nghiem')
else:
  x = -b/a

print(f'{x:.2f}')