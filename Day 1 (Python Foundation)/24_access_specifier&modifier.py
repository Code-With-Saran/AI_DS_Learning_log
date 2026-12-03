# ACCESS SPECIFIER OR MODIFIER
'''It allow the access limit or modifier for both variable and methods in the class and object'''
'''Access specifier has three actions 1.Public
                                      2._Protector
                                      3.__Private'''
'''Access specifier is set the access for variable and methods'''
'''Access specifier have the handelling capacity in same class, different class with have parent and child relation
   and stranger class (there is no relattion between two class) '''
# ACCESS SPECIFIER TO VARIABLES
# ACCESS SPECIFIER IN INSIDE THE PARENT CLASS
class parent: #parent class
    def __init__(self):
        self.public_var='public' # In this line we create the public access to variable
        # we create the public access variable asusual
        self._protected_var='protected' # In this line we create the _protected access to variable
        # we create the protected access variable should in single under score (_)
        self.__private_var='private' # In this line we create the __private access to variable
        # we create the private access variable should in double under score (__)

    def access_from_same_class(self):    
        print("Execution from same class variable access specifier or inside the parent class")
        print("public : ",self.public_var) # here we access public variable inside the parent class
        print("protected : ",self._protected_var) # here we access protected variable inside the parent class
        print("private : ",self.__private_var) # here we access private variable inside the parent class


pa=parent()
pa.access_from_same_class()

# ACCESS SPECIFIER IN SUB OR CHILD CLASS FROM PARENT CLASS
class child(parent): #child class
    def access_from_child_class(self):
        print("Execution from child class variable access specifier from the parent class")
        print("public : ",self.public_var) # here we access public variable from parent class through child class
        print("protected : ",self._protected_var) # here we access protected variable from parent class through child class
        
        # here we use exception error handelling because private access specifier can't access through child class.
        try:
            print("private : ",self.__private_var) # here we access private variable from parent class through child class
        except AttributeError:
            print("you can't access the 'private access specifier variable' in parent class through child class")    
ch=child() 
ch.access_from_child_class() 

# ACCESS SPECIFIER THROUGH STRANGER CLASS OR THIRD PERSON CLASS
class stranger:
    def access_from_stranger_class(self,parent_class): 
        '''# In this line we use one more argument it access the parent class,
             and here parent class is subsitute the "pa" object it is derived from parent class object'''
        print("Execution from stranger class variable access specifier from the parent class")
        print("public : ",parent_class.public_var) # here we access public variable from parent class through stranger class
        print("protected : ",parent_class._protected_var) # here we access protected variable from parent class through stranger class
        # In that above line there is no recomendation to use in the python access specifier protected variable
        # here we use exception error handelling because private access specifier can't access through stranger class.
        try:
            print("private : ",parent_class.__private_var) # here we access variable private from parent class through stranger class
        except AttributeError:
            print("you can't access the 'private access specifier variable' in parent class through stranger class")

st=stranger() 
st.access_from_stranger_class(pa)
'''# Here we pass ((pa)-->parent class) in stranger class object because we have to access 
the parent class variable to done the operation'''

'''IF WE WANT TO ACCESS THE ACCESS SPECIFIER OF PRIVATE VARIABLE IN (SUB CLASS OR CHILD CLASS) 
AND (STRANGER CLASS OR THIRD PERSON CLASS) WITHOUT EXPCEPTION HANDELLING, 
HERE IT HAS POSSIBLE BY PYTHON THAT THE REASON ACCESS SPECIFIER IS ALSO ACT AS TOY'''
# ABOVE SCENARIO EXAMPLE
# NAME MANGELING
# IN CHILD CLASS SCENARIO
class child(parent): #child class
    def access_from_child_class(self):
        print("Execution from child class variable access specifier from the parent class")
        print("public : ",self.public_var) # here we access public variable from parent class through child class
        print("protected : ",self._protected_var) # here we access protected variable from parent class through child class
        print("private : ",self._parent__private_var)
'''here we access the access specifier variable private from parent class through child class 
by adding _(parent class name) here parent class name is parent'''
ch=child() 
ch.access_from_child_class() 

# IN STRANGER CLASS SCENARIO
class stranger:
    def access_from_stranger_class(self,parent_class): 
        '''# In this line we use one more argument ti access the parent class,
             and here parent class is subsitute the "pa" object it is derived from parent class object'''
        print("Execution from stranger class variable access specifier from the parent class")
        print("public : ",parent_class.public_var) # here we access public variable from parent class through stranger class
        print("protected : ",parent_class._protected_var) # here we access protected variable from parent class through stranger class
        print("private : ",parent_class._parent__private_var) # here we access variable private from parent class through stranger class
'''here we access the access specifier variable private from parent class through stranger class 
by adding _(parent class name) here parent class name is parent'''
# It is properly denoted as "NAME MANGALING" (_(parent class name))

st=stranger() 
st.access_from_stranger_class(pa)
'''# Here we pass ((pa)-->parent class) in stranger class object because we have to access 
the parent class variable to done the operation'''  

#REAL TIME SCENARIO
'''Private Access Modifier (__) - Banking System: Used to hide sensitive data like a __balance. 
This ensures the balance cannot be modified directly (e.g., account.__balance = 1000000) 
but only through secure methods like deposit() or withdraw().'''
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Private variable

    def deposit(self, amount):# here this one is secure access to balance update through access specifier in priavte variable access
        self.__balance += amount  # Controlled access
        print("owner name :",self.owner)
        print("account balance",self.__balance)

ba=BankAccount("saran",10000000) # here we pass the arguments through the class object creation 
ba.deposit(700000)    









