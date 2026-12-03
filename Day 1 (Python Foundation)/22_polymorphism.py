# POLYMORPHISM
'''Polymorphism , poly--> many or multiple
                  morphism--> different form or characteristics
It act as multi behaviour in that particular operations'''

'''In polymorphism there is have two methods in generally
   1. Method over riding
   2. Method over loading (here method over loading is not in python, in case if we want to use that we go for java)'''

# METHOD OVER RIDING
class office:
    def receptinist(self): # parent class
        print("welcome to our office")
class hr(office):
    def employee(self): #child class
        print("access granted") 
    def receptinist(self): 
# in this line we over ride the parent class method through chlid class method is should method over riding & plymorphism
        print("welcome to our office, how may i help you")           

hr1=hr()
hr1.employee()
hr1.receptinist()
