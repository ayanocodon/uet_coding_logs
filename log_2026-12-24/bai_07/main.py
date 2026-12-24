a = float(input())
b = float(input())
c = float(input())
if a == 0:
  if b == 0:
    if c == 0:
      print('Vo so nghiem')
    else:
      print('Vo nghiem')
  else:
    x = -c/b
    print(f"Nghiem x = {x:.2f}")
else:
  delt = b**2 - 4*a*c

  if delt < 0:
    print('Vo nghiem')
  elif delt == 0:
    xk = -b / (2*a)
    print(f'Nghiem kep x = {xk:.2f}')
  else:
    x1 = (-b + delt**0.5)/(2*a)
    x2 = (-b - delt**0.5)/(2*a)
    if x1 > x2:
      x1, x2 = x2, x1
    print(f'Nghiem x1 = {x1:.2f}, x2 = {x2:.2f}')