n=7
st=1
sp=4
num=1

for x in range(n):
    for y in range(sp):
        print(" ",end=' ')
    for z in range(st):
        print(num,end=' ')
        num=num+1
    print()
    num=1
    if (x<n//2):
       sp=sp-1
       st=st+2
    else:
        sp=sp+1
        st=st-2
#output   
#         1 
#       1 2 3
#     1 2 3 4 5
#   1 2 3 4 5 6 7
#     1 2 3 4 5
#       1 2 3
#         1