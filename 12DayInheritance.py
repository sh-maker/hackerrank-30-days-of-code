class Person:
	def __init__(self, firstName, lastName, idNumber):
		self.firstName = firstName
		self.lastName = lastName
		self.idNumber = idNumber
	def printPerson(self):
		print("Name:", self.lastName + ",", self.firstName)
		print("ID:", self.idNumber)

class Student(Person):
    def __init__(self, firstName, lastName, idNumber, scores):
        super().__init__(firstName, lastName, idNumber)
        self.scores = scores
    
    def calculate(self):
        avgMarks = sum(self.scores)/len(self.scores)
        if 90<=avgMarks<=100:
            self.Grade = "O"
        elif 80<=avgMarks<90:
            self.Grade = "E"
        elif 70<=avgMarks<80:
            self.Grade = "A"
        elif 55<=avgMarks<70:
            self.Grade = "P"
        elif 40<=avgMarks<50:
            self.Grade = "D"
        else:
            self.Grade = "T"
        
        return self.Grade
        

line = input().split()
firstName = line[0]
lastName = line[1]
idNum = line[2]
numScores = int(input()) # not needed for Python
scores = list( map(int, input().split()) )
s = Student(firstName, lastName, idNum, scores)
s.printPerson()
print("Grade:", s.calculate())