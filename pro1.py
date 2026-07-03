hari=[]
hari=int(input("enter the num:"))
hari.append(hari)

# variable type name and length of list
print(type(hari))
print(len(hari))
print(hari)

#find the max and min number in list
print(min(hari))
print(max(hari))

#add element in list (append = end of list)
hari.append(50)
print(hari)

#add element in list (insert = specific position)
hari[5]=60
print(hari)

hari.insert(2, 100)
print (hari)

hari.insert(0, "haeiom")
print(hari)

#remove element in list (pop = end of list)
hari.pop()
print(hari)
#remove element in list (remove = specific element)
hari.remove(3)
print(hari)
hari.remove(hari[0])
print(hari)

#access element in list
print(hari[0])

# reverse and sort the list  and square of list 
hari.reverse()
print(hari)

hari.sort()
print(hari )

print("square of list is:", [i**2 for i in hari])

#find the even and odd number in list
total=0
count=0
for i in hari :
    if  i%2==0:
        print (i, 'is even number ')
        count += 1
       
    else:
        print(i, "is odd number")
        total += 1
print("total even number is:", count)
print("total odd number is:", total)