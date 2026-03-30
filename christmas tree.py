n=int(input())
for i in range(1,n+1):
    space=n-i #formula how much space will print
    for space in range(1,space+1): #for calculate how much space needed
        print(f" ", end=" ") #use for print space
    star=(i-1)*2+1 #formula use for print star
    for j in range(1,star+1):
        print(f"*", end=" ")
    print()
