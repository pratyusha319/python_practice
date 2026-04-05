# factors of a given number

n=int(input('enter a number: '))
print(f' factors of {n} are: ')
for x in range(1,n//2+1 ):
    if n%x==0:
        print(x,end=' ')
