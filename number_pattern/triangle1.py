n=5
st=1
num=1
for x in range(n):
    for y in range(st):
        print(num,end=' ')
        num=num+1
    print()
    st+=1
    num=1
#output   
# 1 
# 1 2 
# 1 2 3 
# 1 2 3 4 
# 1 2 3 4 5