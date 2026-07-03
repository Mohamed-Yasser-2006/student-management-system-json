import json
try :
    file=open("students.json","r")
    students=json.load(file)
    file.close()
except :
    students=[]
while True :
    print("1-Add Student")
    print("2-Show Students")
    print("3-Search Student")
    print("4-Update Student")
    print("5-Delete Student")
    print("6-Show Avrage Grade")
    print("7-Show Top Student")
    print("8-Show Student Count")
    print("9-Clear All Students")
    print("10-Exit")
    
    choice=input("Choose:")
    
    if choice == "1":
        name=input("Enter Name:")
        age=int(input("Enter Age:"))
        grade=int(input("Enter Grade:"))
        students.append({
            "name":name,
            "age":age,
            "grade":grade
        })
        file=open("students.json","w")
        json.dump(students,file)
        file.close()
        print("Added Successfuly")
        print("-"*20)
    elif choice == "2":
        if len(students) == 0:
            print("No Student")
        else :
            for student in students:
                print("Name:",student["name"],"-","Age:",student["age"],"-","Grade:",student["grade"])
        print("-"*20)
    elif choice == "3":
        found=False
        search_name=input("Enter Name:")
        for student in students: 
            if student["name"] == search_name:
                print("Name:",student["name"],
                    "-","Age:",student["age"],
                    "-","Grade:",student["grade"])
                found=True
        if not found:
            print("Student Not Found") 
        print("-"*20)
    elif choice == "4":
        found=False
        old_name=input("Enter Old Name:")
        new_name=input("Enter New Name:")
        for student in students:
            if student["name"] == old_name:
                student["name"] = new_name
                found=True
        if found:
            file=open("students.json","w")
            json.dump(students,file)
            file.close()
            print("Updated Successfully")
        else:
            print("Student Not Found")
        print("-"*20)
    elif choice == "5":
        found=False
        delete_name=input("Enter Name:")
        for student in students:
            if student["name"] == delete_name:
                students.remove(student)
                found=True
                break
        if found:
            file=open("students.json","w")
            json.dump(students,file)
            file.close()
            print("Deleted Successfully")
        if not found:
            print("Student Not Found")
        print("-"*20)
    elif choice == "6":
        if len(students) == 0:
            print("No Student")
        else :
            total=0
            for student in students:
                total=total+student["grade"]
            average=total/len(students)
            print("Average:",average)
        print("-"*20)
    elif choice == "7":
        if len(students) == 0:
            print("No Student")
        else :
            top_student=students[0]
            for student in students:
                if student["grade"] > top_student["grade"]:
                    top_student=student
            print("Name:",top_student["name"],
                  "Age:",top_student["age"],
                  "Grade",top_student["grade"])
        print("-"*20)
    elif choice == "8":
        print("Students Count:",len(students))
        print("-"*20)
    elif choice == "9":
        students=[]
        file=open("students.json","w")
        json.dump(students,file)
        file.close()
        print("Cleared Successfully")
        print("-"*20)
    elif choice == "10":
        print("Good Bye")
        break