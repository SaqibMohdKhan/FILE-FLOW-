#BUILDING AN CRUD OPERATION SYSTEM USING FILE HANDLING IN PYTHON 

from pathlib import Path 

import os 

def createfile():
    try:
        name=input("enter name of the file to be created:")
        path=Path(name)
        if not path.exists():
            with open(path,"w") as fs:
                data=input("enter the data:")
                fs.write(data)
            print(" file created successfully ")
        else:
            ("file name already exists")
    except Exception as err:
        print(f"error occured in exception as {err}")

    
def readfile():
    pass

def updatefile():
    pass

def deletefile():
    pass

print("enter 1 to create a file:")

print("enter 2 to read a file:")

print("enter 3 to update a file:")

print("enter 4 to delete a file:")

a=int(input("\n enter your response"))
print("entered response is :",a)

if a==1:
    createfile()

if a==2:
    readfile()

if a==3:
    updatefile()

if a==4:
    deletefile()
