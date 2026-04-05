n=5
st=1
num=5
for x in range(n):
    for y in range(st):
        print(num,end=' ')
        num=num-1
    print()
    st+=1
    num=5
#output   
# 5 
# 5 4 
# 5 4 3 
# 5 4 3 2 
# 5 4 3 2 1 