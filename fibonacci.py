n=int(input("enter no of terms:"))
a=0
b=1
if n<=0:
    print("enter valid number")
elif n==1:
    print(a)
else:
    print( a, end=", ")
    print( b, end=", ")
    for i in range(2,n):
        c=a+b
        print( c, end=", ")
        a=b
        b=c
