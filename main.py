print("Welcome to the Student Data Organizer!") 

student_list = [] 

while True : 

    print("\nSelect an option:") 

    print("1. Add Student") 
    print("2. Display All Students") 
    print("3. Update Student Information") 
    print("4. Delete Student") 
    print("5. Display Subjects Offered") 
    print("6. Exit") 

    print() 

    choice = int(input("Enter your choice: ")) 

    print() 

    
    if choice ==1: 
      
      print("Enter Student Details:") 
      student_id=int(input("Student ID : ")) 
      name=input("Name : ") 
      age=int(input("Age : ")) 
      grade=input("Grade : ") 
      dob=input("Date of Birth (YYYY-MM-DD) : ")	 
      subject_list=input("Subject : ").split(",") 
 
      subject = set() 
 
       
      for sub in subject_list: 
          subject.add(sub.strip()) 
      print() 
 
      info=(student_id , dob) 
 
      student = { 
            "name": name, 
            "age": age, 
            "grade": grade, 
            "subjects": subject,  
            "info": info 
        } 
      student_list.append (student) 
 
 
      print() 
      print("Student added successfully!") 
 
 
    elif choice == 2: 
        print("Display All Student") 
 
        for student in student_list: 
            print( 
                f"Student ID: {student['info'][0]} | " 
                f"Name: {student['name']} | " 
                f"Age: {student['age']} | " 
                f"Grade: {student['grade']} | " 
                f"Subject: {student['subjects']}" 
            ) 
 
 
    elif choice == 3: 

        print("Update Student Information") 
 
        student_id = int(input("Enter Student ID : ")) 
 
        for student in student_list: 
            print("") 
 
            if student["info"][0] == student_id: 
                print("Enter new details:") 
 
 
                student["name"] = input("Name: ") 
                student["age"] = int(input("Age: ")) 
                student["grade"] = input("Grade: ") 
            
                subject_input = input("Subjects (comma separated): ").split(",")
                subject_set = set()
                for sub in subject_input:
                    subject_set.add(sub.strip())
                student["subjects"] = subject_set
 
                print() 
                print("Student Information Updated Successfully!") 
                
 
        else: 
            print("Student Not Found!") 
 
 
    elif choice ==4 : 
       
       print("Delete Student")  

       std_id = int(input("Enter your student id : ")) 
       for std in student_list: 
          if std["info`"][0]==std_id: 
             student_list.remove(std) 
             print("Student Deleted Successfully!") 
            
        
       else : 
          print("Id Not Match") 
      
          
    elif choice == 5: 
        
        all_subject = set() 
    
        for student in student_list:  
            
            if "subjects" in student:  
                
                subjects = student["subjects"]
                
                for sub in subjects:  
                    all_subject.add(sub)
        
        print("Subjects Offered") 
        
        if all_subject:
            for subject in sorted(all_subject):
                print(subject)
        else:
            print("No Subjects Found!")
    
    elif choice == 6: 
        print("Exit the Program")  
        print("Thank you for using Program")

        break  

    else:
        print("Invalid number you must choice number under (1 to 6) number.")
        