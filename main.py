n=int(input("enter your number : "))
def checkifpower(n):
    if(n<=0):
        return False
    if(n==1):
        return True
    if(n%4==0):
        return checkifpower(n/4)
    return False

if(checkifpower(n)):
    print("The number is a power of 4")
else:
    print("The number is not a power of 4")