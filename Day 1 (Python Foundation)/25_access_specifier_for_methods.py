# ACCESS SPECIFIER IN METHODS
'''It allow the access limit or modifier for both variable and methods in the class and object'''
'''Access specifier has three actions 1.Public
                                      2._Protector
                                      3.__Private'''
'''Access specifier is set the access for variable and methods'''
'''Access specifier have the handelling capacity in same class, different class with have parent and child relation
   and stranger class (there is no relattion between two class) '''

# ACCESS SPECIFIER IN METHODS
# ACCESS SPECIFIER INSIDE THE CLASS (METHODS) 
class parent:
    def public_method(self): # here we create the public access specifier for method
        # we create the public access method asusel
        print("Public Method")  
    def _protected_method(self): # here we create the protected access specifier for method
        # we create the protected access method should in single under score (_)
        print("Protected Method")
    def __private_method(self): # here we create the private access specifier for method
        # we create the private access method should in double under score (__)
        print("Private Method")
    def access_from_same_class(self):
        print("Execution from same class method access specifier or inside the parent class")  
        self.public_method() # here we access public method inside the parent class
        self._protected_method() # here we access protected method inside the parent class
        self.__private_method() # here we access private method inside the parent class
pa=parent()
pa.access_from_same_class()

# ACCESS SPECIFIER IN SUB OR CHILD CLASS FROM PARENT CLASS (METHOD)
class child(parent):
    def access_from_child_class(self):
        print("Execution from child class method access specifier from parent class")
        self.public_method() # here we access public method from parent class through child class
        self._protected_method() # here we access protected method from parent class through child class

        # here we use exception error handelling because private access specifier can't access through child class.
        try:
            self.__private_method() # here we access private method from parent class through child class
        except AttributeError:
            print("you can't access the 'private access specifier method' in parent class through child class")    

ch=child()
ch.access_from_child_class()   

# ACCESS SPECIFIER THROUGH STRANGER CLASS OR THIRD PERSON CLASS (METHOD)
class stranger:
    def access_from_stranger_class(self,parent_class):
        '''# In this line we use one more argument it access the parent class,
             and here parent class is subsitute the "pa" object it is derived from parent class object'''
        print("Execution from stranger class method access specifier from the parent class")
        parent_class.public_method() # here we access public method from parent class through stranger class
        parent_class._protected_method() # here we access protected method from parent class through stranger class
        # In that above line there is no recomendation to use in the python access specifier protected method
        # here we use exception error handelling because private access specifier can't access through stranger class.
        try:
            parent_class.__private_method()
        except AttributeError:
            print("you can't access the 'private access specifier method' in parent class through stranger class")    
st=stranger()
st.access_from_stranger_class(pa)   
'''# Here we pass ((pa)-->parent class) in stranger class object because we have to access 
the parent class variable to done the operation'''     
        


