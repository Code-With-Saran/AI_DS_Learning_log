# INSTANCE, CLASS AND STATIC METHODS
class example:
    def instance_method(self): # here we create the normal method it should be a instance method
        print("It is instance class method")
        # This method is depand the object to execute the operation like (normal class method)

    @classmethod # here @ is denoted as annotation we call the class method like @classmethod
    def class_method(cls):
        print("It from class method")
        # This mehtod is not depand any oject to execute the operation. It is depand on the class 
        # If we want the method from its class itself we use the @classmethod 

    @staticmethod # Here we use the stactic method create as @staticmethod 
    def static_method():
        print("It from static method")  
        # It is not depands on both class anobject in the class method 
        # # If we want the method like indepently from both class and object we use the static method      
ex=example()
ex.instance_method()

example.class_method()
example.static_method()


# WORK FLOW EXAMPLE FOR THAT CLASSMETHOD IN THE CLASS
class company:
    company_name="VTech D" # here this line in global variable
    @classmethod # here this one is class method denotaion it represent that method should in classmethod
    def ceo(cls,new_name):
        cls.company_name=new_name

company.ceo("VTech Mass") # here we access the method through the class not in object it shoild known as classmethod
print(company.company_name)

# WORK FLOW EXAMPLE FOR STATICMETHOD IN THE CLASS
class cart:
    @staticmethod # here this one is static method denotaion it represent that method should in staticmethod
    # static method does not depand any object and class also, it basically help like utility helper. it just execute when we directly call from the class 
    def add(*args):
        print(*args)
cart.add("tomato","onoin","carrot") # here we call the method just in class name and just pass the        


        

