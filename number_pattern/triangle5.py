n=5
st=1
sp=n-1
num=5
for x in range(n):
    for y in range(sp):
        print(" ", end=' ')
    for z in range(st):
        print(chr(num+64),end=' ')
        num=num-1
    print()
    st+=1
    num=5
    sp-=1
#output   
#         E 
#       E D
#     E D C
#   E D C B
# E D C B A