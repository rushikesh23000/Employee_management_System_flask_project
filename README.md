# Employee Management System

A simple Employee Management System built using **Python, Flask, PostgreSQL, HTML, and CSS**. This project allows users to manage employee records by performing CRUD (Create, Read, Update, Delete) operations.

---

## Features

- View Employee Records
- Add New Employee
- Edit Employee Details
- Delete Employee
- PostgreSQL Database Integration
- Simple and Responsive User Interface

---

## Technologies Used

- Python
- Flask
- PostgreSQL
- HTML5
- CSS3
- SQL

---

## Project Structure

```
Employee_Management_System/
│
├── app.py
├── requirements.txt
├── README.md
│
├── database/
│   └── employee.sql
│
├── static/
│   └── style.css
│
└── templates/
    ├── index.html
    ├── add_employee.html
    └── edit_employee.html
```

---

## Database Setup

1. Open PostgreSQL.
2. Create a database:

```sql
CREATE DATABASE employee_db;
```

3. Run the SQL script:

```sql
\i employee.sql
```

or execute the SQL file from pgAdmin.

---

## Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/Employee-Management-System.git
```

### Navigate to the project

```bash
cd Employee-Management-System
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Database

Open `app.py` and update the PostgreSQL connection details.

```python
conn = psycopg2.connect(
    host="localhost",
    database="employee_db",
    user="postgres",
    password="YOUR_PASSWORD",
    port="5432"
)
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

---

## Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000/
```

---

## CRUD Operations

- Create Employee
- View Employee
- Update Employee
- Delete Employee

---

## Future Enhancements

- Search Employee
- Login Authentication
- Bootstrap UI
- Department Dropdown
- Flash Messages
- Employee Photo Upload

---

## Author

**Rushikesh Khairnar**

GitHub: https://github.com/yourusername

---
