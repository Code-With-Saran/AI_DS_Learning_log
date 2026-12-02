#LOCAL -> ENCLOSING -> GLOBAL -> BUILT IN VARIABLE SCOPE

fashion_company="MASS" # here this is global variable
def dress_type():
    no_of_quantity=(int(input("Enter youur uantity : "))) # local variable
    def cost():
        pay_m="gpay" # enclosing variable
        print(f"{fashion_company} your quantity is {no_of_quantity} and your payment method is {pay_m}")
    cost()
dress_type()
print(__file__) # built in variable it find the path os the particular file 