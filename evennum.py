
# Que.8:  find the even/odd number 1 to 20 
#even 

n=int (input("enter the num:"))
print("enen num :")
for i in range(2,n+1,2):
    print( i)

#odd num

n=int(input("enter the num:"))

print("odd num :")
for i in range(1,n+1,2):
    print(i)



#Que.9 print the 1 to 4 num and 5 is hariom rajput like 1234hariom rajput 6789ha ra 

n=1
for i in range(1,n+1):
    print(i)
    if (i==5) :
         print("hariom")


# 10. print the number of squar

n=int (input("enter the num:"))

for i in range(1,n+1):
    print(i**2)
    

# Que.11: print the multiplication table 

n=int(input("enter the num:"))

for i in range(1,n+1):

    for j in range(1,10+1):
         print(i,"*",j ,"=",i*j )
  
#12. print name in lover case latter

name=["hariom rajput"]
print(type(name))
