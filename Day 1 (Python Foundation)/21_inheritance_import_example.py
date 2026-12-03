from inheritance import shirt
# This line execute the link between parent and child class from different source or file

class tailor(shirt): # it inhert the parent class fron the inheritance.py
    def order(self):
        print("your order is placed!... ")
    def customer_id(self):
        print("welcome sir!... do u have customer id") # in this line we overwite the method through the chils class
ta=tailor()
ta.customer_id()
ta.order()        
    