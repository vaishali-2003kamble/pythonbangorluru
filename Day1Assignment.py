
'''
1)What is list in python ?
list is mutable ,we can modify the list,orederd,it can strore different data types
e.g
list1=[11,22,"vaishali",10.4]
print(list1)


#2)how do you create an empty list?

list1=[]
print(list1)
list1=()
print(list1)


#3)how do you get the length of the list?

list1=[11,22,"vaishali",10.4]
print(len(list1))
print(list1)



#4)How to access the first elemnt of the list
list1=[11,22,"vaishali",10.4]
print(list1[0])



#5)How to access the last elemmnt of the list?
list1=[11,22,"vaishali",10.4]
print(list1[-1])


#6)How to slice the list
list1=[11,22,"vaishali",10.4]
print(list1[1:3])



#7.how to append and element in the list
list1=[11,22,"vaishali",10.4]
print(list1.append(20))
print(list1)


#8) how to insert an element an index 2
list1=[11,22,"vaishali",10.4]
list1.insert(2,"vishal")
print(list1)



#9)how to remove value from the list
list1=[11,22,"vaishali",10.4]
list1.remove(22)
print(list1)



#10)how to delete byelemnt by index
list1=[11,22,"vaishali",10.4]
list1.pop(2)
print(list1)



#11)How to sort the list
list1=[5,6,7,8,93,2,1]
list1.sort()
print(list1)



#12)How to reverse the list
list1=[1,2,3,4,5,6,7,8,9]
list1.reverse()
print(list1)

list1[::-1]
print(list1)



#13)How to ckeck the value exits in the list
list1=[1,2,3,4,5,6,7,8,9]

num=2
if num in list1:
    print("yes the value is exit")
else:
    print("no")


#14) how to extend the one list with another list
list1=[1,2,3,4,5,6,7,8,9]
list1.extend(([10,11]))
print(list1)


#15)How to copy a list

list1=[1,2,3,4,5,6,7,8,9]
list2=list1.copy();
print(list2)


#16) what is tuple
a tuple is immutable and not in order ,



#17)How do you create a tuple
tuple1=(1,2,"vaishali",2,4)
print(tuple1)


#18)create a single element tupe
tuple1=(1)
print(tuple1)



#19)How to access the tuple elemnt
tuple1=(1,2,"vaishali",2,4)
print(tuple1[2])



#20 Can you modify atuple
no we cant modify the tuple



#21)Convert tuple to list
tuple1=(1,2,"vaishali",2,4)
list1=list(tuple1)
print(list1)

#22)Convert tuple to list
list1=[1,2,3,4,56]
tupel1=tuple(list1)
print(tupel1)




#23) What does the range generate
range(7) 1 2 3 4 5 6




#24)range start and stop example

for i in range(1,10):
    print(i)


#25) range start stop step
for i in range(1,11,2):
    print(i)


#26)Print number 1 to 5

for i in range(1,6):
    print(i)


#27)Print all the element of the list
list1=[1,2,3,4,56]
for i in list1:
    print(i)


#28)sum all the numbers inthe list
list1=[1,2,3,45,6,7]
total=0
for i in list1:
    total=total+i
print(total)


#29)Print Even numbers

list1=[1,2,3,45,6,7]
for i in list1:
    if i%2==0:
        print(i)



#30)Count elment using loop

list1=[1,2,3,4,5,6,7,8,9]
count1=0
for i in list1:
    count1=count1+1

print(count1)


#31)Simple if condition
num =100
if 10<num:
    print("yes")
else:
    print("no")


#32 if else example

numbers=22
if numbers%2==0:
    print("EVEN")
else :
    print("ODD")



#33 if elif else

score=75
if score>90:
    print("Grade A")
elif score>=80 and score<=70:
    print("Grade B")
else :
    print("Fail")



#34ckeck multiple condition

age=20
citizen= "India"
if age<18:
    print("you cant vote")
elif age>=18 and  citizen== "India":
    print("you can Vote")
else:
    print("You can not vote")



#35 Membership test

if 2 in [1,2,3]:
    print("found")
else:
    print("not found")



#36 Find the legth of the string

user="vaishali"
print(len(user))

#37 Convert to upeercase
user="vaishali"
upercase=user.upper()
print(upercase)


#38 Check if the letter start eith letter
user="vaishali"
yes=user.startswith("v")
print(yes)



#39 replace the word with new word

user="vaishali"
yes=user.replace("vaishali","vishal")
print(yes)



#40 Split the string
user="this is my country"
ans=user.split()
print(ans)



#41 How to claer the list
list1=[1,2,3,4,5,6,7,8,9]
list1.clear()
print(list1)



#42 Counnt occeurec of value

list1=[1,2,3,4,5,6,7,8,9,1,2,1,1,1,1]
count1=list1.count(1)
print(count1)



#43 find the index f the value
list1=[1,2,3,4,5,6,7,8,9,1,2,1,1,1,1]
index1=list1.index(6)
print(index1)


#44 remove the ast elemnt
list1=[1,2,3,4,5,6,7,8,9]
list1.pop()
print(list1)



#45 concatenate the two list

list1=[1,2,3,4,5,6,7,8,9,1,2,1,1,1,1]
list2=["vaishali","vishal","kamble"]
list3=list1+list2
print(list3)

#46 multiply the list
list1=[1,2,3,4,5,6]*3
print(list1)



#47 Check if the list is empty or not

list1=[]
if not list1:
    print("list1 is empty")
else:
    print("list1 is not empty")



#48 How to loop with index and  value together

list1=[1,2,3,4,5,6,7,8,9,1,2,1,1,1,1]
for i,value in enumerate(list1):
    print(i,value)

#49)how to get max  and min elemnt i the list
list1=[1,2,3,4,5,6,7,8,9,1,2,1,1,1,1]
maximum=max(list1)
minimum=min(list1)
print("max",maximum)
print("min",minimum)

 #50) what is differnece betweeen expend and append
 extend - many elemen we can add  at the end of  list
 appned- only one element is inserted  at the end  list

list1=[11,22,"vaishali",10.4]
print(list1.append(20))
print(list1)

list1=[11,22,"vaishali",10.4]
print(list1.append([10,20]))
print(list1)

'''

