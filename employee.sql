-- Department Table
CREATE TABLE department (
    dept_id SERIAL PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL
);

-- Employee Table
CREATE TABLE employee (
    emp_id SERIAL PRIMARY KEY,
    emp_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(15),
    designation VARCHAR(50),
    salary NUMERIC(10,2),
    joining_date DATE,
    dept_id INT REFERENCES department(dept_id)
);

-- Insert Departments
INSERT INTO department (dept_name)
VALUES
('HR'),
('IT'),
('Finance'),
('Sales');

-- Insert Employees
INSERT INTO employee
(emp_name,email,phone,designation,salary,joining_date,dept_id)

VALUES
('Rahul Sharma','rahul@gmail.com','9876543210','Python Developer',55000,'2025-02-10',2),

('Priya Patil','priya@gmail.com','9876543211','HR Executive',42000,'2025-01-15',1),

('Amit Singh','amit@gmail.com','9876543212','Accountant',48000,'2025-03-05',3);