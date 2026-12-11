'''
*
* *
* * *
* * * *
* * * * *
* * * *
* * *
* *
*
'''
n = int(input())
for i in range(1, 2*n):
    for j in range(n):
        if j < i and i <= n:
            print("* ", end="")
        elif j < 2*n-i and i > n:
            print("* ", end="")
    print()
