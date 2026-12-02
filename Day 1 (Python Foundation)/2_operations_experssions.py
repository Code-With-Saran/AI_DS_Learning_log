# here the simple example to add gst on what u purchased
recieved_amo=(int(input("Recieved Amount :"))) # get input fronm user
print("U purchased : ",recieved_amo) # print of recivied input
gst=recieved_amo*0.18 # calculation for gst
total=recieved_amo+gst # add that gst amount to recieved amount and store in total variable
print(f"Your total amount after gst : {total}") # print statement after add all taxes

# task to give discount to that user based on recieved amount
if recieved_amo>=1200:
    discount=total*0.10
    total-=discount
    print(f"After 10% discount : {total} ")
else:
    print(f"Your purchased cost is not applicable for discount, if want discount u must purchse 1200 or above")   
print("Thank u for purchasing our shop!!!!!!!") 
    
#logical operations 
print("Welcome to show ticket booking platform") 
user=(int(input("Enter the age : ")))
student=(input("are u student: "))
if user>=65 or student=="yes":
    print(f"your 50% offer is applicable for u")
else:
    print(f"u are not eligible to 50% discount")    