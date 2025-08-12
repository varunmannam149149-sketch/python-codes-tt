#program to find the addition and division of the numbers 

a= int(input("Enter a value:"))
b=int(input("Enter b value:"))
def add(m,n):
  return m+n

def div(m,n):
  if n==0:
    print("Division is not possible")

  else:
    return m/n

c= add(a,b)
d=div(a,b)
print(c,d)
