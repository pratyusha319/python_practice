n=5
st=1
sp=n-1
num=1
for x in range(n):
    for y in range(sp):
        print(" ", end=' ')
    for z in range(st):
        print(num,end=' ')
        num=num+1
    print()
    st+=2
    num=1
    sp-=1
#output   
#         1 
#       1 2 3
#     1 2 3 4 5
#   1 2 3 4 5 6 7
# 1 2 3 4 5 6 7 8 9