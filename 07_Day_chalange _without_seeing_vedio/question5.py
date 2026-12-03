"""
Question: Define a class which has at least two methods and a constructionr which an defult one and the  and the non paramati parame collage , collage number , collage location  and the parmeter  assine person : getString: to get a string from
console input printString: to print the string in upper case. Also please include simple 
test function to test the class methods.
"""
class InputOutString(object):
    def __init__(self):
        self.s = ""
    def getstring(self):
        self.s = input()
    def printString(self):
        print(self.s.upper())

strObj = InputOutString()
strObj.getstring()
strObj.printString()


"""
crate the class Collegecade  with using the method inputdata and the display . create the constructor  default constructor
parameterized constructor ,  non parameterize constructor . 
"""

class StudentsCard:
    def __init__(self):
        self.collegename = "ED-Mark College"
        self.location = " kalanki, kathmandu"
        self.Phone_number = 988888888
        self.url = "ED_Mark@college"

    def student(self):
        self.name = input("Enter the name of student: ")
        self.subject = input("Enter the name of subject: ")
        self.phone_no = input("Enter the name of phone_no: ")
        self.address = input("Enter the address of student: ")

    def Display(self):
        print("--------------------------")
        print(f"-----{self.collegename}----")
        print(f"{self.location}.{self.Phone_number}")
        print(f"name=", self.name)
        print(f"subject=", self.subject)
        print(f"phone_no=", self.phone_no)
        print(f"address=", self.address)
        print(f"--------{self.url}-------")

if __name__ == "__main__":
    student1= StudentsCard()
    student1.student()
    student1.Display()
    



