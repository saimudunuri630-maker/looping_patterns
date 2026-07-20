# * * * *
# * * * *
# * * * *
# * * * *
#for loop
n=4
for i in range(1,n+1):
    for j in range(1,n+1):
        print("*",end=" ") 
#while loop
i=1
while i<=5:
    j=1
    while j<=5:
        print("*",end=" ")
        j+1
    print()
    i+1

#2question
# * * * * *
# * * * * *
# * * * * *
m=3
n=5
for i in range(1,m+1):
    for j in range(1,n+1):
        print("*",end=" ")
    print()
#while loop
m=3
n=5
i=1
while i<=m:
    j=1
    while j<=n:
        print("*",end=" ")
        j+=1
    print()
    i+=1
#3 question
# *
# * *
# * * *
# * * * *
# * * * * *
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
#while loop
n=5
i=1
while i<=n:
    j=1
    while j<=i:
        print("*",end=" ")
        j+=1
    print()
    i+=1
#4 question
#         *
#       * *
#     * * *
#   * * * *
# * * * * *
n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for st in range(i):
        print("*",end=" ")
    print()
# 5 question
# * * * * *
# * * * *
# * * *
# * *
n=5
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    for sp in range(n-i):
        print(" ",end=" ")
    print()
# 6 question
# * * * * *
#   * * * *
#     * * *
#       * *
#         *
n=5
for i in range(n,0,-1):
    for sp in range(n-i):
        print(" ",end=" ")
    for st in range(i):
        print("*",end=" ")  
    print()
# 7 question
#       *
#     * * *
#   * * * * *
# * * * * * * *

n=4
for i in range(n):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i+1):
        print("*",end=" ")
    print()
# 8 question
#     *
#   * * *
# * * * * *
#   * * *
#     *
n=4
for i in range(1,n+1):
    for spaces in range(n-i):
        print(" ",end=" ")
    for stars in range(2*i-1):
        print("*",end=" ")
    print()
for i in range(n-1,0,-1):
    for spaces in range(n-i):
        print(" ",end=" ")
    for stars in range(2*i-1):
        print("*",end=" ")
    print()
# 9 question
#  *       *
#  * *   * *
#  * * * * *
#  * *   * *
#  *       *
n=4
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    for spaces in range(2*(n-i)-1):
        print(" ",end=" ")
    for j in range(i):
        if i==n and j==0:
            print("*",end=" ")
    print()
for i in range(n-1,0,-1):
    for j in range(i):
        print("*",end=" ")
    for spaces in range(2*(n-i)-1):
        print(" ",end=" ")
    for j in range(i):
        if i==n and j==0:
            print("*",end=" ")
    print()
# 10 question 
#  *
#  * *
#  * * *
#  * * * *
#  * * *
#  * *
#  *
n=4
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()
for i in range(n-1,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()
#11 question
#        *
#      * *
#    * * *
#  * * * *
#    * * *
#      * *
#        *
n=4
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()
# 12 question
# * * * *
#   * * *
#     * *
#       *
#     * *
#   * * *
# * * * *
n=4
for i in range(n,0,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()
#13 question
# *
# * *
# * * *
# * * * *
# * * * * *
n=5
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()
#14 question
# * * * * *
# * * * *
# * * *
# * *
# *
n=5
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()
# 15 question
#       *
#     * *
#   * * *
# * * * *
n=4
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()
# 16 question
# * * * *
# *     *
# *     *
# * * * *
row=4
col=4
for i in range(1,row+1):
    for j in range(1,col+1):
        if i==1 or j==1 or i==row or j==col:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

# 17 question
# * * * * *
# *       *
# *       *
# * * * * *
row=4
col=5
for i in range(1,row+1):
    for j in range(1,col+1):
        if i==1 or j==1 or i==row or j==col:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
# 18question
# *
# * *
# *   *
# *     *
# * * * * *
n=4
for i in range(1,n+1):
    for j in range(1,i+1):
        if j==1 or i==1 or i==n or j==i:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
#19 question
#         *
#       * *
#     *   *
#   *     *
# * * * * *
n=4
for i in range(1,n+1):
    for j in range(1,n-i):
        print(" ",end=" ")
    for k in range(i):
        if i==n or i==1 or k==0 or k==i-1:
            print("*",end=" ")
    print()

# 20 question
# * * * * *
# *     *
# *   *
# * *
# *
n=5
for i in range(n-1,0,-1):
    for j in range(i):
        if i==n-1 or i==1  or j==0 or j==i-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
#21 question
# * * * * *
#   *     *
#     *   *
#       * *
#         *
n=5
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        if i==n-1 or i==1 or k==0 or k==i-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
# 22question
#       *
#     *   *
#   *       *
# * * * * * * *
n=4
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        if i==n  or k==0 or k==2*i-2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
#23 question
#     *
#   *   *
# *       *
#   *   *
#     *
n=4
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        if i==n  or k==0 or k==2*i-2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
n=4
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        if i==n  or k==0 or k==2*i-2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
#24 question
#hallow butterfly
n=4
for i in range(1,n+1):
    for j in range(0,i):
        if j==0 or j==i-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for s in range(0,2*(n-i)-1):
        print(" ",end=" ")
    for j in range(0,i):
        if i==n and j==0:
            continue
        else:
            if j==0 or j==i-1:
                print("*",end=" ")
            else:
                print(" ",end=" ")
    print()
for i in range(n-1,0,-1):
    for j in range(0,i):
        if j==0 or j==i-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    for s in range(0,2*(n-i)-1):
        print(" ",end=" ")
    for j in range(0,i):
        if i==n and j==0:
            continue
        else:
            if j==0 or j==i-1:
                print("*",end=" ")
            else:
                print(" ",end=" ")
    print()
    #25 question
    # .Hollow Hourglass Pattern
n=5
for i in range(n,1,-1):
    for s in range(0,n-i):
        print(" ",end=" ")
    for j in range(0,2*i-1):
        if j==0 or j==2*i-2 or i==n:
             print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
for i in range(1,n+1):
    for s in range(0,n-i):
        print(" ",end=" ")
    for j in range(0,2*i-1):
        if j==0 or j==2*i-2 or i==n:
             print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
#26 question
# .Increasing Number Triangle
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
#27 question.
# Repeating Row Number Triangle
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i,end=" ")
    print()

#28.Continuous Number Triangle
n=4
k=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(k,end=" ")
        k+=1
    print()
    # 29.Reverse Row Number Triangle
n=5
for i in range(1,n+1):
    for j in range(i,0,-1):
        print(j,end=" ")
    print()
    #30 question
    # .Inverted Number Triangle
n=5
for i in range(n,0,-1):
    for j in range(i,0,-1):
        print(j,end=" ")
    print()
    #31.question
    # Right-Aligned Number Triangle
n=5
for i in range(1,n+1):
    for s in range(0,n-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        print(j,end=" ")
    print()
#32.question
# Pyramid Number Pattern
n=4
for i in range(1,n+1):
    for s in range(0,n-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        print(j,end=" ")
    for k in range(i-1,0,-1):
        print(k,end=" ")
        
    print()
    #33 question
    # .Even Number Triangle
n=5
for i in range(1,n+1):
    m=2
    for j in range(1,i+1):
        print(m,end=" ")
        m+=2
    print()
    #34 question
    # .Odd Number Triangle
n=5
for i in range(1,n+1):
    m=1
    for j in range(0,i):
        print(m,end=" ")
        m+=2
    print()
    #35.
    # question
    # Pascal’s Triangle
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        if i==j:
            print("1",end=" ")
        else:
            print(j,end=" ")
    print()
1 