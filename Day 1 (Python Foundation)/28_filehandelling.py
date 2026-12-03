# FILE HANDELLING IN PYTHON 
# Here we read, write, create and so on operations are done by this method

# WRITE OPEARTION IN FILE HANDELLING 
"""file=open("notes.txt","w") # here we create the file and open it for access the file to read or modify the data
# Here we use the "w" it denote as write operation and in that place we decide what mode that we acess the file 
# In write operation it should overwrite the entire file 
file.write("hi welcomw to the file handelling in python\n") 
# in this line we write the some data in that file created or moidify
file.write("here the  operation is write somthing in the file through the python file\n")
# in this line we write the some data in that file created or moidify and \n is used for new line creation in that operation
file.close()
# In this line we close the file wehich we we open to do some operation""" 


# READ OPERATION IN FILE HANDELLING
"""file=open("notes.txt","r")
data=file.read()
print("data inside the file \n",data)
file.close()"""

# APPEND OPEARION IN FILE HANDELLING
"""file=open("notes.txt","a") # here we use the append operation in that file operation 
file.write("this is the new line were we added")
file.close()"""

# WORK FLOW OF WITH BLOCK IN FILE HANDELLING
"""# in this line we implement the with block method,when we use it we no need to close the file after the opearion is done
# it close automatically whent he file handelling operation is done   
with open("notes.txt","r") as file:
    for line in file: # here we use the for loop to print the data from that particular file 
        print(line.strip()) # strip() function is used to remove the extra sapce from that data"""

# EXAMPLE FOR FILE HANDELLING IN FEED BACK FROM USER TO SAVE THAT
feedback=input("enter your feed back of our today session : ")
with open("feedback.txt","a") as log:
    log.write(feedback+"\n")
print("your valuable feedback is saved in today session\n THANK U") 

# WORK FLOW OF "READLINE" METHOD
""" in that method of readline it used for read the particular line in that dataset or file, 
because let us conside that the data has the stored capacity above 10GB like that 
we cant read that data asusal so we use the readline method"""
with open("feedback.txt","r") as re:
    print(re.readline().strip()) # in this method we use the method readline, so it print the first line in that data 
    print(re.readline().strip())  # in this method we use the method readline, so it print the second line in that data
    print(re.readline().strip())  # in this method we use the method readline, so it print the third line in that data"""

# WORK FLOW OF WHILE IN FILE HANDELLING METHOD
""" in that example we should find the particular line and can read all the line shoould present in the 
file named as data file using while loop"""
with open("D:\python\data.txt") as da:
    while True: # Here we use the while loop 
        line=da.readline() # Assing of line variable to perform the task 
        #read all the line present in the file
        if not line:# In this line we have to check that the line present in that file 
            break
        if "error" in line:# Here that the has error worh it fetch and print that one 
            print("There is an error",line.strip()) # Strip is used for eleminates the gap in between them     

