def add(*args):
    total=0
    for i in args:
        total+=i
    return total
print(add(1,2,3,4,5,6,7,8,9,0))        

def profile(**kwargs):
    print("your profile")
    for key,value in kwargs.items():
        print(f"{key}:{value}")
print(profile(name='saran',age=23,city='salem'))

a=[1,2,3,4,5,6]
add=0
for b in a:
    add+=b
print(add) 

c=[97,23,45,102,12,10,333]
large=0
for n in c:
    if n>=large:
        large=n    
print("largest no in the list",large) 

#TO FIND SECOND LARGEST NUMBER IN THE LIST
#a=[20,30,40,10,8,7,103]

a=[97,23,45,102,12,10,333,20,30,40,10,8,7,103,444]
largest1=0
largest2=0
for num in a:
    if num>largest1: 
        '''here the largest1 is low value comapre to num so largest1 is go to second 
        largestnumber and num is go to firts largest value'''
        largest2=largest1
        largest1=num
    elif num>largest2: #here camparatively num is greater than largest2
        largest2=num  
print(f"first lareg value{largest1}second largest value{largest2}")            
               





























                   

                



