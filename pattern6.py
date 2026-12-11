'''
*********
 *******
  *****
   ***
    *
'''
n=int(input())
res=(2*n)
for i in range(1,n+1):
    for j in range(1,res):
        if(j>=i and j<=(res-i)):
            print('*',end='')
        else:
            print('',end=' ')
    print()