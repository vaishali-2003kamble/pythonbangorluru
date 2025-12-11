'''
#1) what is dictionay in python
a dictionry is key and value pairwise
dict1={"name":"vaishali",
       "age":22}


#2 how do you accesss value using key
dict1={"Name":"Vaishali","age":22,"add":"Maharashtra"}
print(dict1["Name"])

#3 How do you add new key value pair

dict1={"Name":"Vaishali","age":22}
dict1["branch"]="CSE"
print(dict1)



#4 How do you update an exsinting value

dict1={"Name":"Vaishali","age":22}
dict1["Name"]="Vishal"
print(dict1)



#5 How do you delete the key from a dictionary

dict1={"Name":"Vaishali","age":22}
del dict1["Name"]
print(dict1)



#6 How to remove and return a value by key

dict1={"Name":"Vaishali","age":22}
dict1.pop("Name")
print(dict1)



#7 How to get all keys
dict1={"Name":"Vaishali","age":22}
print(dict1.keys())


#8 How to get all values
dict1={"Name":"Vaishali","age":22}
print(dict1.values())



#9 How to get all key and value pair
dict1={"Name":"Vaishali","age":22}
print(dict1.items())


#10 How to check if key exits or not
dict1={"Name":"Vaishali","age":22}
if "age" in dict1:
    print("yes")
else:
    print("no")



#11 create an empty dictionay
dict2={}
print(dict2)

dict3=dict()
print(dict3)

#12 how to merger to dictionary
d1={"name":"vaishali"}
d2={"age":22}
d1.update(d2)
print(d1)


#13 print numbers from 1 to 5

for i in range(1,6):
    print(i)



#14 loop through dictionay keys
dict1={"Name":"Vaishali","age":22}
for keys in dict1:
    print(keys)



#15 loop through key and value pair

dict1={"Name":"Vaishali","age":22}
for keys, values in dict1.items():
    print(keys," : ",values)



#16 sum all values in the list
list1=[1,2,3,4,5,6]
total=0
for i in list1:
    total=total+i
print(total)


#17 loop through string
for i in "python" :
     print(i,end=" ")



#18 loop with index and values
list1=[1,2,3,4,5,6]
for index , values in enumerate(list1):
    print("index ",index,"Values ",values)

#19 if else example

numbers=22
if numbers%2==0:
    print("EVEN")
else :
    print("ODD")



#20 if elif else

score=75
if score>90:
    print("Grade A")
elif score>=80 and score<=70:
    print("Grade B")
else :
    print("Fail")



#21 ckeck multiple condition

age=20
citizen= "India"
if age<18:
    print("you cant vote")
elif age>=18 and  citizen== "India":
    print("you can Vote")
else:
    print("You can not vote")

#25 define simple function
def hello():
     print("hello")
hello()


#26 function with paramter
def square(x):
    return x*x
print(square(3))


#27 function with multiple paramter
def add(a,b,c):
    return a+b+c
res=add(1,2,3)
print(res)

#28 function with default paramter
def hello(name="ravi"):
    print("hello",name)

#29 function returning mutiple values
def all(a,b):
    return a+b,a*b
print(all(2,3))

#30 calling a function
res=square(5)


#31 function that print all the key of dictionary
dict1={"Name":"Vaishali","age":22}
def show_key(dist1):
    for k in dist1:
        print(k)

print(show_key(dict1))


#32 Function with variable argument

def variable_argument(*num):
   return sum(num)
print(variable_argument(1,2,3,4,5,6,7))

#33 function with kwargs

def show(**kwargs):
    for index, values in kwargs.items():
        print(index," : " ,values)

print(show(name="vaishali",age=23))

#34 lambda function example
square = lambda num:num*num
print(square(4))



#35 write a loop only print dictionay values only
dict1={"Name":"Vaishali","age":22}
for vales in dict1.values():
    print(vales)


#36 count how many keys are i the dictionary

dict1={"Name":"Vaishali","age":22}
count=0
for i in dict1:
    count=count+1
print(count)


#37 print all the even numbers in the list

list1=[1,2,3,4,5,6]
for i in list1:
    if i%2==0:
        print(i)


#38 function to check the number is positive or not

def positive_number(num):
    if num>0:
        return ("positive")
    else:
        print("negative")

print(positive_number(-5))


#39 function to count vowels in the string

def vowels_find(name):
    count=0
    for i in name:
        if i in "aeiouAEIOU":
            count=count+1

    return count

print(vowels_find("vaishali laxman kamble"))



#40 function to return largest value from the list
list1=[1,2,3,4,5,633,22,3,4]
print(max(list1))

#41 convert dictionay keys to list

dict1={"Name":"Vaishali","age":22}
key_list=list(dict1.keys())
print(key_list)



#42 loop to print except 5

for i in range(1,7):
    if i==5:
        continue
    print(i)



#43 stop loop  when number becomes 7

for i in range(1,10):
    if i==7:
        break
    print(i)



#44 Create a function to return dictionary keys sorted
dict1={"name":"Vaishali","age":22,"branch":"cse"}
def sort(dict1):
    return sorted(dict1.keys())

print(sort(dict1))



#45 write a function to check if key exist in dctionry
dict1={"name":"Vaishali","age":22,"branch":"cse"}
def key_exitin(dict1,keys):
    return keys in dict1
print(key_exitin(dict1,"address"))



# intermediate python question and answers

#1 How to loop through both keys and in a dictionary

dict1={"name":"Vaishali","age":22,"branch":"cse"}
for keys,values in dict1.items():
    print(keys,values)

#2 what  happens if we use dict.get(key) when the key does not exit
 #--> it return and  none insteaed of the error
dict1.get(keys)

#3 what d you give default value using get()
value=dict1.get("name",0)

#4 how do you remove all the element from the  dictionary
dict1.clear()

#5 how do copy a dictionay  without linking them
new_dict=dict1.copy()
print(new_dict)

#6 what is dictionay compersion ? given an example
squares={x :x*x for x in range(10)}
print(squares)

#7 create a dictionary from two list (key+values)
keys=["Name","age"]
values=["Vaishali",22]
d=dict(zip(keys,values))
print(d)


#8 sort a dictionay by key
dict1={"name":"Vaishali","age":22,"branch":"cse"}
d1=sorted(dict1.keys())
d=sorted(dict1.items())
print(d1)
print(d)

#9 sort the dictionay by its values
dict1={"name":"Vaishali","age":22,"branch":"cse"}
d=sorted(dict1.items(),key=lambda item: item[1])
print(d)





#10 merge two dictionay by using 3.9 + python version

dict1={"name":"Vaishali","age":22,"branch":"cse"}
dict2={"prn":"22UCS059"}
d3=dict1 | dict2
print(d3)


#11 how to you loop through a list with both index and item

list11=[1,2,3,4,5,6]
for i,val in enumerate(list11):
    print(i,val)



#12 what is nested loop ? give an example
for i in range(5):
    for j in range(2):
        print(i,j)

#13 use a loop to flatten a nested list
matrix =[1,2,3,4,5,6,7]
flat=[]
for sub in matrix:
    for item in sub:
        flat.append(item)


#14 what does the break do inside a loop
stops a loop immedeatly

#15 what does continue do
skips the current intreation  and move to the next



#16create a list of square using list compernsion

square=[x*x for x in range(10)]
print(square)



 #17 loop through dictionay values only
dict1={"name":"Vaishali","age":22,"branch":"cse"}
for i in dict1.values():
    print(i)


#18 loop through the list until value is 20 then stop
list1=[1,23,4,5,20,4,56,7,8,80]
for i in list1:
    if i==20:
        break
    print(i)

#19loop through the charcter in astring except vowels
user="Vaishali"
for i in user:
    if i in "aeiouAEIUO":
        continue
    print(i)


# 20 find the first even number using loop +break
list1=[1,2,3,4,5,6,7]
for i in list1:
    if i%2==0:
        break
    print(i)



#21 ckeck if the number is betweeen 10 and 20 inclusive
num=15
if num>=10 and num<=20:
    print("in Range")


#22 check if the string is alphabetic and length is > 5
user="Vaishali"
if user.isalpha() and len(user)>5:
    print("string is alphabetic and length is > 5")


#23 multiple condition with OR
role="admin"
if role=="admin" or role=="manager":
    print("Grant Ascess")


#24 nested if for validation
age=19
country="india"
if age>=18:
    if country=="india":
        print(" We can vote")


#25 using not in conditiong
user_login="Vaishali"
if not "Vai":
    print(" pleses Login ")

#26 ternary condition experssion
n=25
result="even" if n%2==0 else "odd"
print(result)


#27 check if the key exit and value is above thershload
dict1={"name":"Vaishali","age":22,"branch":"cse","score":90}
if "score" in dict1 and dict1["score"]>80:
    print("great")


#28 compare two list for equality
list1=[1,2,3,4,5]
list2=[1,2,3,4,5]
if list1==list2:
    print("list1 and list2 are equal")
else:
    print("list1 and list2 are not equal")


#29 check if list is not empty
list1=[1,2,3,4,5]
if list1:
    print("list have item")
else:
    print("list not have item")

#30complex condition example
age=18
he="employed"
profession="has_spesilist"
if (age>=18 and he=="employed") or profession=="has_spesilist" :
    print("Approved")


#31 function with default argument
def greet(name="vaishali"):
    print("Hello " + name)
print(greet())

#32 function returning mutiplr values
def all(a,b):
    return a+b,a*b

print(all(4,5))


#33 function with  variable argument (args)
def total(*num):
    return sum(num)
print(total(1,2,3,4,5,6,7,8,9))


#34 function with keyword of argument(kwargs)
def total(**data):
    print(data)

print(total(name="Vaishali",age=18,he="employed"))


#35recursive function (factorial)
def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
print(fact(5))

#36 lambda function example
l,b=10,10
area=lambda l,b:l*b
print(area(l,b))


#37 function returning another function
def outer():
    def inner():
        return "inner"
    return inner()

print(outer())


#38 higher order function
def apply(func,num):
    return func(num)

print(apply(lambda x: x + 10,3))


#39 function with type hints
def add(a,b:int)->int:
    return a+b
print(add(3,4))

#40 using function inside the loop
numbers=[1,2,3,4,5,67,8,9]
def iseven(num):
    return num%2==0
for n in numbers:
    if iseven(n):
        print(n)



#41 function with list paramter returning flitered list
def get_even(nums):
    return [n for n in nums if n%2==0]

print(get_even([1,2,3,4,5,67,8,9]))

#42 function to count frequency of the item in list
list1=[1,2,3,4,5,6,7,1,2,1,2,3,4,6]
def freq(list1):
    d={}
    for i in list1:
        d[i]=d.get(i,0)+1
    return d
print(freq(list1))
#43 function with both *args and kwargs
def add(*num,**num1):
    print(num,num1)
print(add(2,3,a=10,b=20))

#44 function that modifies a dictionary
dict1={"name":"vaishali","age":24}
def modifiesdict(dict1,name):
    dict1["name"]=name

modifiesdict(dict1,"vishal")
print(dict1)

#45 function that return true only when both condition match
def informatio(name,age):
    if name=="Vaishali" and age>=18:
        return "true"
    else:
        return "false"

print(informatio("Vaishali",18))

'''