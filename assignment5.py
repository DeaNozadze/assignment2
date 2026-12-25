#1
a = int(input('input number'))
if a < 0:
    print('negative number can not have a factorial')
for i in range(1,a):
    a = a * i
print(a)



#2
for i in range(1,10):
    for j in range(1,10):
        print(f"{i} x {j} = {i*j}")



#3
pay = 50
print('you have 50 GEL to pay')
arr = [5,10,20]
c = 0
while c < 50:
    b = int(input('insert 5, 10, 20   '))
    if b not in arr:
        print('cash is not valid')
        continue
    c = c + b
    if pay - c > 0:
        print(f'you have {pay - c} GEL left ')
    
if c == pay:
    print('you have paid!')
elif c > pay:
    print(f'ხურდა გეკუთვნით {c - pay} ოდენობით')
        

