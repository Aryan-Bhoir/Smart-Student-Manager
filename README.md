
# 📘 **Smart Student Manager**

Smart Student Manager is a Python + MySQL console-based application designed for efficient student record handling.
It provides a secure admin login, complete CRUD operations, and a menu-driven interface for smooth data management.

---

## 🚀 Features

### 🔐 **Admin Login**

* Secure login before accessing any features
* Prevents unauthorized access

### 👨‍🎓 **Student Operations**

* Add a new student
* View all students
* Search student by ID
* Search student by Name
* Update student details
* Delete a student record

### 🗄️ **Database Integration**

* Uses **MySQL database (`studentdb`)**
* Records stored safely using `mysql-connector-python`

---

## 🛠️ **Tech Stack**

* **Python 3**
* **MySQL**
* **mysql-connector-python**
* **Console-based UI**

---

## 📦 **Setup Instructions**

### 1️⃣ Install Required Package

```
pip install mysql-connector-python
```

### 2️⃣ Create Database in MySQL

Run this in phpMyAdmin or MySQL CLI:

```sql
CREATE DATABASE studentdb;
```

### 3️⃣ Create Table

```sql
USE studentdb;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    course VARCHAR(100)
);
```

### 4️⃣ Run the Program

```
python student_system.py
```

### 5️⃣ Login Credentials

```
Username: aryan
Password: demo1234
```

---

## 📸 **Console Preview**

```
=========== Admin Login ===========
Enter username:
Enter password:

===================================
       Smart Student Manager       
===================================
1. Add Student
2. View Students
3. Search Student by ID
4. Search Student by Name
5. Update Student
6. Delete Student
7. Exit
===================================
```

---

## 👨‍💻 **Author**

**Aryan Bhoir**
Python Developer | Database Enthusiast

---

## ⭐ **Support**

If you like this project, don’t forget to ⭐ star the repository!
