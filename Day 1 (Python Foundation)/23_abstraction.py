# ABSTSRCTION IN OOPS
'''It work as condition attain in parent class methods as (@abstractmethod) to order the child class to over ride the parent class method '''
'''It construct the condition in parent class to over ride that parent class methods through child class, 
   if we not do that the entire code will not execute'''
from abc import ABC,abstractmethod
class feature_development(ABC): # parent class 
    @abstractmethod # here it has condition abstract to that method
    def login_page(self):
        pass
    @abstractmethod # here it has condition abstract to that method
    def home_page(self):
        pass
    @abstractmethod # here it has condition abstract to that method
    def logout_page(self):
        pass
'''Important note: we dont create the object for the parent class in abstraction methods'''    

class developer(feature_development):
    def login_page(self): # Here this line over ride the parent class method through child class
        print("welcome to login page")
    def home_page(self): # Here this line over ride the parent class method through child class
        print("welcome to home page")
    def logout_page(self): # Here this line over ride the parent class method through child class
        print("successfully logout")   
'''Important note: If we forgot to over ride the parent class method through the child class it shows error, 
   because in parent class methos have @abstractmethod '''
d1=developer()
d1.login_page()
d1.home_page()
d1.logout_page()   

    


