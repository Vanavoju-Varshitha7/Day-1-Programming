'''
* * * * * 
  * * * * 
    * * * 
      * * 
        * 
'''

n = 5  # Number of rows

for i in range(n):
    for j in range(n):
        if j < i:
            print("  ", end="")
        else:
            print("* ", end="")
    print()
