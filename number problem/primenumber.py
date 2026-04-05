# prime number or not


n=int(input(' Enter a number:'))
if n>1:
    for x in range(2, n//2+1):
        if n%x==0:
            print(f'{n}not a prime number')
            break
    else:
     print(f'{n} is a prime number')
else:
    print(f'{n} not a prime number')