from flask import Flask, render_template, request, redirect
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    host="localhost",
    database="employee_db",
    user="postgres",
    password="d05096523",
    port="5432"
)

cursor = conn.cursor()

# Home Page
@app.route('/')
def home():

    cursor.execute("""
    SELECT employee.emp_id,
           employee.emp_name,
           department.dept_name,
           employee.designation,
           employee.salary
    FROM employee
    JOIN department
    ON employee.dept_id = department.dept_id
    ORDER BY employee.emp_id
    """)

    employees = cursor.fetchall()

    return render_template("index.html", employees=employees)


# Add Employee
@app.route('/add', methods=['GET', 'POST'])
def add_employee():

    if request.method == "POST":

        name = request.form['emp_name']
        email = request.form['email']
        phone = request.form['phone']
        designation = request.form['designation']
        salary = request.form['salary']
        joining = request.form['joining_date']
        dept = request.form['dept_id']

        cursor.execute("""
        INSERT INTO employee
        (emp_name,email,phone,designation,salary,joining_date,dept_id)
        VALUES(%s,%s,%s,%s,%s,%s,%s)
        """,
        (name,email,phone,designation,salary,joining,dept))

        conn.commit()

        return redirect('/')

    return render_template("add_employee.html")


# Edit Employee
@app.route('/edit/<int:id>', methods=['GET','POST'])
def edit_employee(id):

    if request.method=="POST":

        name=request.form['emp_name']
        email=request.form['email']
        phone=request.form['phone']
        designation=request.form['designation']
        salary=request.form['salary']
        joining=request.form['joining_date']
        dept=request.form['dept_id']

        cursor.execute("""
        UPDATE employee
        SET emp_name=%s,
            email=%s,
            phone=%s,
            designation=%s,
            salary=%s,
            joining_date=%s,
            dept_id=%s
        WHERE emp_id=%s
        """,
        (name,email,phone,designation,salary,joining,dept,id))

        conn.commit()

        return redirect('/')

    cursor.execute(
        "SELECT * FROM employee WHERE emp_id=%s",
        (id,)
    )

    employee=cursor.fetchone()

    return render_template("edit_employee.html",employee=employee)


# Delete Employee
@app.route('/delete/<int:id>')
def delete_employee(id):

    cursor.execute(
        "DELETE FROM employee WHERE emp_id=%s",
        (id,)
    )

    conn.commit()

    return redirect('/')


if __name__=="__main__":
    app.run(debug=True)