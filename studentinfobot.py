students=[]
def add_student():
    roll=int(input("enter roll no:"))
    name=input("enter name:")
    branch=input("enter branch:")
    marks=input("enter 3 sub marks seprated by space: ").split()
    marks=list(map(int,marks))
    email=input("enter email:")
    student={"roll": roll,"name":name,"branch":branch,"email":email,"marks":marks }
    students.append(student)
    print("student added Sucessfully\n")
def display_all():
    if not students:
      print("no students are available.\n")
      return
    for student in students:
      print(f"rollno   :{student['roll']}")
      print(f"name     :{student['name']}")
      print(f"branch   :{student['branch']}")
      print(f"marks    :{student['marks']}")
      print(f"email    :{student['email']}")
      print(f"total    :{sum(student['marks'])}")
      print(f"average  :{sum(student['marks'])/len(student['marks']):.2f}")
    print()
def search_student():
  roll=int(input("enter roll:"))
  for student in students:
    if student["roll"]==roll:
       print(f"\n student found:{student}\n")
       return
  print("student not found.\n")
def update_student():
  roll=int(input("enter roll no:"))
  for student in students:
      if student['roll']==roll:
        print("what do you want to update")
        print("1.name\n 2.branch\n 3.email\n 4.marks")
        choice=input("enter choice:")
        if choice == '1':
           student["name"]=input("enter new name")
        elif choice == '2':
           student["branch"]=input("enter new name")
        elif choice == '3':
           marks=input("enter new marks.").split()
           student["marks"]=list(map(int,marks))
        elif choice == '4':
           student["email"]=input("enter new email")
        else:
           print("Invalid coice!")
        print("update successfully\n")
        return
  print("student not found\n")
def delete_student():
  roll=int(input("enter roll no to delete:"))
  global students
  original_length=len(students)
  students=[s for s in students if s["roll"]!=roll] 
  if len(students)<original_length:
     print("student delete successfully\n")
  else:
     print("student not found\n")
def filter_by_marks():
  thresold = int(input("enter marks thresold(total):"))
  print(f"\nstudent scoring above {thresold}:")
  for student in students:
    total = sum(student["marks"])
    if total>=thresold:
       print(f"{student['name']}|total:{total}")
  print()
def show_topper():
  if not students:
     print("no student records ")
     return
  topper = max(students,key=lambda s:sum(s["marks"]))
  print(f"\nTopper is :{topper['name']} with total{sum(topper['marks'])}\n")
def menu():
  while True:
     print("___student Info bot____")
     print("1.add student")
     print("2.display")
     print("3.search")
     print("4.update")
     print("5.delete") 
     print("6.filtered my marks")
     print("7.show topper")
     print("8.exit")
     choice=input("enter your choice: ")
     if choice == '1':
         add_student()
     elif choice == '2':
         display_all()
     elif choice == '3':
         search_student()
     elif choice == '4':
         update_student()
     elif choice == '5':
         delete_student()
     elif choice == '6':
         filter_by_marks()
     elif choice == '7':
         show_topper()
     elif choice == '8':
        print("Exiting")
        break
     else:
        print("Invalid choice\n")
menu()
