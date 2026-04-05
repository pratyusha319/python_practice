n=5
st=1
sp=n-1

for x in range(n):
    for y in range(sp):
        print(" ",end=' ')
    for z in range(st):
        print("*",end=' ')
    print()
    sp=sp-1
    st=st+2
#output   
#         * 
#       * * *
#     * * * * *
#   * * * * * * *
# * * * * * * * * *