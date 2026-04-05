n=7
st=1
sp=4
num=1

for x in range(n):
    num=1
    for y in range(sp):
        print(" ",end=' ')
    for z in range(st):
        print(num,end=' ')
        num=num+1 if z<st//2 else num-1
    print()
    
    if (x<n//2):
       sp=sp-1
       st=st+2
    else:
        sp=sp+1
        st=st-2
#output   
#         1 
#       1 2 1
#     1 2 3 2 1
#   1 2 3 4 3 2 1
#     1 2 3 2 1
#       1 2 1
#         1