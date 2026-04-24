import csv
def load_list():
    students = []
    with open("file.csv",'r', newline="") as f:
        data = csv.reader(f)
        for i  in data:
         students.append(i) 
    return students

students = load_list()


def update_list():
    with open("file.csv",'w', newline="") as f:
         w = csv.writer(f)
         w.writerows(students)

     

def AddStudent():
    id = input("Enter youre id : ")
    name = input("Enter youre name : ")
    marks = input("Enter youre marks : ")
    students.append([id,name,marks])
    update_list()
    print("Student Added Sucesfully ")

def UpdateStudent():
    id = input("Enter youre id : ")
    for student in students:
     if student[0] == id:
        name = input("Enter youre name : ")
        marks = input("Enter youre marks : ")
        student[1]  = name
        student[2]  = marks
        update_list()
        break
    else:
         print("students not found ")


def DeleteStudent():
    id = input("Enter youre id : ")
    for student in students:
     if student[0] == id:
      students.remove(student)
      update_list()
      break
    else: 
        print("students not found ")


def displayStudent():
    if not students:
        print("No students ")
    else:
        for s in students:
            print(s)

def searchStudent():
    id = input("Enter youre id : ")
    for student in students:
      if student[0] == id:
          print(student)
          break
    else:
        print("not found ")

while True:
    print("1.Add Students ")
    print("2.Update Students ")
    print("3.Delete Students ")
    print("4.Displaye  Students ")
    print("5.searchStudent  Students ")
    print("6.Exit  ")

    a = input("Enter a Number : " )
    if a == "1":
        AddStudent()
    elif a == "2":
        UpdateStudent()
    elif a == "3":
        DeleteStudent()
    elif a == "4":
        displayStudent()
    elif a == "5":
        searchStudent()
    elif a == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice, try again ")
    
  