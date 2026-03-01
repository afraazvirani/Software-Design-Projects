class Course: #creating a class for course
    def __init__(self):
        self.course_roster = []  #initializing roster

    def update_course(self, student):
        self.course_roster.append(student)  #appending the students into the roster

    def get_deans_list(self):
        deans_list = []   #initializing dean's list
        for x in self.course_roster: #checking through the list of roster
            GPA = x.getGPA()    #getting the GPA for each of the student's in the list of roster
            if float(GPA) >= 3.5:  #comparing the GPA against threshold for dean's list.
                deans_list.append(x) #if the threshold is met the student is added to the dean's list
        return deans_list

class Student:   #creating a class for Student
    def __init__(self,first_name,last_name,gpa):  #initialization
        self.first_name = first_name
        self.last_name = last_name
        self.gpa = float(gpa)

    def getGPA(self): #creating a function for returning the GPA
        return self.gpa

    def __str__(self):  #formatting the string for when the dean's list is to be printed.
        return f"{self.first_name} {self.last_name} (GPA: {self.gpa})"

Student1 = Student("Henry", "Nguyen", 3.5)  #creating objects for students
Student2 = Student("Brenda", "Stern", 2.0)
Student3 = Student("Lynda", "Robinson", 3.2)
Student4 = Student("Sonya", "King", 3.9)

course = Course() #creating object for course
course.update_course(Student1) #adding students into the course.
course.update_course(Student2)
course.update_course(Student3)
course.update_course(Student4)

list = course.get_deans_list() #creating object for dean's list.
print("Dean's list:")
for x in list: #printing students in dean's list.
    print(x)