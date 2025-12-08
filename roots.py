a=int(input())
b=int(input())
c=int(input())
root1=0
root2=0
d = (b**2)- 4*a*c
root1 = (-b + (d**(0.5)))/ 2*a
root2 = (b + (d**(0.5)))/ 2*a
print(f"{root1,root2}")