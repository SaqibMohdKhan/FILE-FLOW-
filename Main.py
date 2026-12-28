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
            print("file name already exists")
    except Exception as err:
        print(f"error occured in exception as {err}")
    
def readfile():
    try:
        name=input("tell your file name:")
        path=Path(name)
        if path.exists():
            with open(path,"r") as fs:
                content=fs.read()
                print(f"content of file is \n {content}")
        else:
            print("file does not exists")
    except Exception as err:
        print(f"an error occured as {err}")      


def updatefile():
    try:
        name=input("tell your file name:")
        path=Path(name)
        if path.exists():
            print(" 1. renaming the file")
            print(" 2. appending the file")
            print(" 3. overwriting the file")

            choice=input(" enter your options ")

            if choice =="1":
                newname=input("enter name of your file:")
                new_path=Path(newname)
                if not new_path.exists():
                    path.rename(new_path)
                    print("renamed sucessfully")
                else:
                    print("file already exists")

            elif choice =="2":
                with open(path,"a") as fs:
                    data=input("enter data to append in file")
                    fs.write(" \n "+data)
                print("successfully appended")

            elif choice =="3":
                with open(path,"w") as fs:
                    data=input("what do you want to overwrite:")
                    fs.write(" \n "+data)
                print("successfully overwritten")
    except Exception as err:
        print(f"error occured as {err} ")


def deletefile():
    try:
        name=input("enter file name which already exists :")
        path=Path(name)
        if path.exists():
            path.unlink()
            print("file delted successfully")
        else:
            print("no such file exists")
    except Exception as err:
        print("error occured as {err}")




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

