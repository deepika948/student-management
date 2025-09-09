# Student Management System

A simple student management system project in Python using Tkinter for the GUI and MySQL for the database.

---

## Features

- Add new student records
- View student details by contact number
- Update student information
- Delete student records
- Clear form fields
- User-friendly graphical interface

---

## Requirements and Installation

**Python Packages:**
- PyMySQL  
  ```
  pip install PyMySQL
  ```
- Tkinter  
  > On Windows, Tkinter is included with Python.  
  > On Linux/Mac, use:
  ```
  sudo apt-get install python3-tk
  ```
  or  
  ```
  pip3 install tk
  ```

**MySQL Server:**  
Install MySQL server and ensure it is running.

---

## Database Setup

1. **Create the Database:**
   ```sql
   create database student_management;
   ```

2. **Create the Table:**
   ```sql
   use student_management;
   create table student_register(
       f_name VARCHAR(50) NOT NULL,
       l_name VARCHAR(50) NOT NULL,
       course VARCHAR(30) NOT NULL,
       subject VARCHAR(50) NOT NULL,
       year INT(10) NOT NULL,
       age INT(10) NOT NULL,
       gender CHAR(10) NOT NULL,
       birth DATE NOT NULL,
       contact VARCHAR(15) NOT NULL,
       email VARCHAR(100) NOT NULL,
       PRIMARY KEY (contact)
   );
   ```

---

## How to Run

1. Clone or download this repository.
2. Edit `credentials.py` to add your MySQL username, password, and database name.
3. Run the application:
   ```
   python main.py
   ```
4. The GUI window will open for you to manage student records.

---

## Troubleshooting

- **ModuleNotFoundError:**  
  Make sure all required packages are installed.
- **MySQL Connection Error:**  
  Check your credentials and that the MySQL server is running.
- **Tkinter Not Found:**  
  Install Tkinter as shown above.

---


