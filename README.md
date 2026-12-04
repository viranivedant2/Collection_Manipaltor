# Student Data Organizer
### A Command-Line Student Record Management System in Python

---

## About Project
The **Student Data Organizer** is a lightweight, menu-driven Command-Line Interface (CLI) application built with Python. It is designed to efficiently manage student records in memory, allowing users to perform essential CRUD (Create, Read, Update, Delete) operations. Additionally, it dynamically tracks and displays a unique, sorted list of all subjects enrolled across the entire student body.

---

## Output Image
> *Note: Replace the link below with the actual path or URL to your terminal screenshot.*

![Student Data Organizer Output](https://via.placeholder.com/800x450.png?text=Add+Your+Terminal+Output+Screenshot+Here)

```text
Welcome to the Student Data Organizer!

Select an option:
1. Add Student
2. Display All Students
3. Update Student Information
4. Delete Student
5. Display Subjects Offered
6. Exit

Enter your choice: 1

Enter Student Details:
Student ID : 101
Name : Alice Smith
Age : 20
Grade : A
Date of Birth (YYYY-MM-DD) : 2006-05-14
Subject : Math, Physics, Computer Science

Student added successfully!
```

---

## Features
* **Add Student:** Register new students with a unique Student ID, Name, Age, Grade, Date of Birth, and a comma-separated list of subjects.
* **Display All Students:** View a clean, formatted summary of all currently enrolled students and their respective details.
* **Update Student Information:** Search for an existing student by their Student ID and modify their name, age, grade, or subjects.
* **Delete Student:** Remove a student's record permanently from the active session using their Student ID.
* **Display Subjects Offered:** Automatically aggregates all subjects across all students, removes duplicates, and prints them in alphabetical order.
* **Interactive Loop:** Continuously prompts the user for actions until the Exit option (`6`) is chosen.

---

## Technologies Used
* **Language:** Python 3.x
* **Core Data Structures:**
  * **Lists (`list`):** Dynamically stores all student dictionary records.
  * **Dictionaries (`dict`):** Organizes individual student attributes (`name`, `age`, `grade`, `subjects`, `info`) using key-value pairs.
  * **Tuples (`tuple`):** Safeguards immutable student identification details (`student_id`, `dob`).
  * **Sets (`set`):** Ensures duplicate-free storage for individual student subjects and the global list of offered subjects.

---

## How to Run
1. **Verify Python Installation:** Ensure you have Python 3 installed on your system by running:
   ```bash
   python --version
   ```
2. **Clone or Download:** Save the source code to a local file named `student_organizer.py`.
3. **Navigate to Directory:** Open your terminal or command prompt and change to the folder containing your file:
   ```bash
   cd path/to/your/folder
   ```
4. **Execute the Program:** Run the script using Python:
   ```bash
   python student_organizer.py
   ```

---

## Project Structure
```text
student-data-organizer/
│
├── student_organizer.py   # Main Python script containing the CLI logic and data handling
├── README.md              # Project documentation
└── assets/                # (Optional) Folder to store your output screenshot images
    └── output.png
```

---

## Conclusion
The **Student Data Organizer** demonstrates how Python's built-in data structures—lists, dictionaries, tuples, and sets—can be combined to build a functional data management tool without external libraries. It serves as a solid foundation for understanding state management in CLI applications and can be easily expanded in the future to include file persistence (JSON/CSV) or database integration.# Collection_Manipaltor
