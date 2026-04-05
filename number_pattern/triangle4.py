n=5
st=1
sp=n-1
num=1
for x in range(n):
    for y in range(sp):
        print(" ", end=' ')
    for z in range(st):
        print(chr(num+64),end=' ')
        num=num+1
    print()
    st+=2
    num=1
    sp-=1
#output   
#         A 
#       A B C
#     A B C D E
#   A B C D E F G
# A B C D E F G H I