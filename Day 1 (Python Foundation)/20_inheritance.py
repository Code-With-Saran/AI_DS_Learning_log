# INHERITANCE IN OOPS 
'''It create the link between two or more class as parent and child class'''
'''It helps 50 percentage of oops concept'''

# SINGLE LEVEL INHERITANCE
class dad: # here this is parent class
    def house(self):
        print("hi welcome to the home")
class son(dad): # Here this is child class,we pass the class dad to the son like this 
    def car(self):
        print("lets go for the trip")
s1=son()
s1.house()
s1.car()

# OVER WRITE THE SINGLE LEVEL INHERITANCE 
class head: # parent class
    def company(self):
        print("company name: techinnovator")
class subhead(head): # Child class
    def empolyee(self):
        print("tech innovators empolyee")
    def company(self): # in this line we over ride the parent class method through the child class
        print("company name : techz innovator")
em=subhead()
em.company()      
em.empolyee()  

# EXAMPLE FOR ACCESS THE CLASS FROM ANOTHER FILE SOURCE
class shirt:
    def customer_id(self):
        print("welcome sir!...")
  # for more see the file name "inheritane_import_example.py"

# MULTI LEVEL INHERITANCE IN OOPS 
class library: # this is the parent class for staff
    def books(self):
        print("welcome to the library")
class staff(library): # this is the parent class for student
    def staff_id(self):
        print("access granted for staff id")      
class student(staff):
    def student_id(self):
        print("access granted for student id")

student_1=student()
student_1.books()
student_1.staff_id()
student_1.student_id()    

# HIRECHCY INHERITANCE IN OOPS
'''The base class is defind as only one,
 in that there are more child class are derived from parent class is should known HIRECHCY'''

'''There is only one parent class and other child classes are derived from that one parent class'''
class team_head:
    def project_1(self):
        print("Lets join the team to manage the task")
class team_A(team_head): # Here child class is derived from team head class
    def prject_2(self):
        print("we are from team A")
class team_B(team_head):# Here child class is derived from team head class
    def prject_3(self):
        print("we are from team B")
class team_C(team_head):# Here child class is derived from team head class
    def prject_4(self):
        print("we are from team C") 
class team_D(team_head):# Here child class is derived from team head class
    def prject_5(self):
        print("we are from team D") 

team1=team_A()
team1.project_1()
team1.prject_2()

team2=team_B()
team2.project_1()
team2.prject_3()

team3=team_C()
team3.project_1()
team3.prject_4()

team4=team_D()
team4.project_1()
team4.prject_5()

# MULTIPLE INHERITANCE IN OOPS 
'''If the class is access the two or more parent classes should known multiple inheritance'''
class company_a:
    def manager_1(self):
        print("head of Super market")
class company_b:
    def manager_2(self):
        print("head of Textile") 
class owner(company_a,company_b): # here the multiple inheritance are derived from two parent class
    def ceo(self):
        print("Lets come for meeting")
ow=owner()
ow.ceo()
ow.manager_1()
ow.manager_2()

# HIGHBRID INHERITANCE IN OOPS
'''We use two or more type of inheritance in a sinle operation or file is should "HIBRID INHERITANCE" '''
