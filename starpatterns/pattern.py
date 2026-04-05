n=7
st=1
sp=4

for x in range(n):
    for y in range(sp):
        print(" ",end=' ')
    for z in range(st):
        print("*",end=' ')
    print()
    if (x<n//2):
       sp=sp-1
       st=st+2
    else:
        sp=sp+1
        st=st-2
#output   
#         * 
#       * * *
#     * * * * *
#   * * * * * * *
#     * * * * *
#       * * *
#         *