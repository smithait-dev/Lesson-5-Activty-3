row=int(input("Enter the number of rows: "))
if row%2==0:
    halfdiamrow=row//2
else:
    halfdiamrow=(row+1)//2
space=halfdiamrow-1
#upper half of the diamond
for a in range(1,halfdiamrow+1):
    for b in range (1,space+1):
        print(end=" ")
    space-=1
    v=1
    for b in range(2*a-1):
        print(v,end="")
        v+=1
    print()
#lower half of the diamond
space=1
for d in range(1,halfdiamrow):
    for e in range(1,space+1):
        print(end=" ")
    space+=1
    v=1
    for e in range(1,2*(halfdiamrow-d)):
        print(v,end="")
        v+=1
    print()