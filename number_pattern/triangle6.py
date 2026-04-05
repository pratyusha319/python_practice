n=5
st=1
sp=n-1
num=1
for x in range(n):
    num=st
    for y in range(sp):
        print(" ", end=' ')
    for z in range(st):
        print(num,end=' ')
        num=num-1
    print()
    st+=1
    sp-=1
#output   
#         1 
#       2 1
#     3 2 1
#   4 3 2 1
# 5 4 3 2 1