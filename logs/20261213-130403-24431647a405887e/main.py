
d = {'name': '', 'age': 0}

ten = input()
sinh = input()
year = int(input())

a = sinh.split('-')
tuoi = year - int(a[2])

if tuoi < 0:
    print(f"Calculated age is negative ({tuoi})!")
else:
    d['name'] = ten
    d['age'] = tuoi
    print(d)
