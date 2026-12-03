# ENCAPSULATION IN OOPS 
""" It just we create the some variable, methods and some operations in the particular class.
 we provide the access for the class like public, _protected and __private based on that operation what we done."""

"""Simply we decide the access control for the particular class is should known as ENCAPSULATION"""

class order:
    def __init__(self,customer_name,items,discount,total_amount):
        self.customer_name=customer_name # here we create the public access specifier variable 
        self.items=items # here we craete the public access specifier variable
        '''because customer name and items are should in public to view or that one common thing'''
        self.__discount=discount #here we create the private access specifier variable
        self.__total_amount=total_amount #here we create the private access specifier variable
        '''because discount and total amount operation are should not in public beacsue in real time scenario 
           there is the business stratergy which that operation got profit we commonly hide that stratergy 
           from customer and also from opponentes,that the reason for use the private and protected access 
           specifier in the class. Here this action or methodology is known as encapsulation   '''
    def __calculate_final(self): # Here we create the private method limit the access for that operation
        return self.__total_amount-self.__discount 
        # here the opertion is to calculate the total amount after apply the discount
    def _access_for_admin_view(self): # here we create the protected access specifier method
        return{
            "customer_name":self.customer_name,
            "items":self.items,
            "discount applied":self.__discount,
            "total_amount":self.__total_amount,
            "final bill":self.__calculate_final()} 
    def customer_view(self): # here we create the public access specifier method
        return {
            "customer_name":self.customer_name,
            "items":self.items,
            "final bill":self.__calculate_final() 

        }
order1=order("saran",['apple','paste','minifan'],500,2000) # Here we create the oject for the class with passed arguments
#Here we create the adminport class to access the method of admine block   
class adminport: # stranger class
    def foradmin(self,order1): #here we pass the oject in the method to access the parent class from stranger class
        return order1._access_for_admin_view() # here we call the method of admin block
#Here we create the customerport class to access the method of customer view block 
class customerport: #stranger class
    def forcustomer(self,order1):# gere we pass the object in the method to access the parent class from stranger class
        return order1.customer_view() # here we call the method of customer view block       

admin=adminport() # here we create the object for the adminport
customer=customerport() # here we create the object for the customer port

print("admin view")
print(admin.foradmin(order1)) 
# here we call the parent class object in it because the parent class order have constructor

print("\n customer view")
print(customer.forcustomer(order1)) 
# here we call the parent class object in it because the parent class order have constructor

        
             

