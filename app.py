
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "change-this-before-production"

DATABASE = "employees.db"


# Connect to SQLite database
def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Create database tables automatically
def initialize_database():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS departments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT,
            department_id INTEGER,
            designation TEXT,
            FOREIGN KEY (department_id) REFERENCES departments(id)
        )
    """)

    # Add sample departments only when the table is empty
    count = connection.execute(
        "SELECT COUNT(*) FROM departments"
    ).fetchone()[0]

    if count == 0:
        connection.executemany(
            "INSERT INTO departments (name) VALUES (?)",
            [
                ("IT",),
                ("HR",),
                ("Finance",),
                ("Marketing",)
            ]
        )

    connection.commit()
    connection.close()


# Dashboard
@app.route("/")
def dashboard():
    connection = get_db_connection()

    total_employees = connection.execute(
        "SELECT COUNT(*) FROM employees"
    ).fetchone()[0]

    total_departments = connection.execute(
        "SELECT COUNT(*) FROM departments"
    ).fetchone()[0]

    recent_employees = connection.execute("""
        SELECT employees.*, departments.name AS department_name
        FROM employees
        LEFT JOIN departments
        ON employees.department_id = departments.id
        ORDER BY employees.id DESC
        LIMIT 5
    """).fetchall()

    connection.close()

    return render_template(
        "dashboard.html",
        total_employees=total_employees,
        total_departments=total_departments,
        recent_employees=recent_employees
    )


# Employee list
@app.route("/employees")
def employees():
    connection = get_db_connection()

    employee_list = connection.execute("""
        SELECT employees.*, departments.name AS department_name
        FROM employees
        LEFT JOIN departments
        ON employees.department_id = departments.id
        ORDER BY employees.id DESC
    """).fetchall()

    connection.close()

    return render_template(
        "employees.html",
        employees=employee_list
    )


# Add employee
@app.route("/employees/add", methods=["GET", "POST"])
def add_employee():
    connection = get_db_connection()

    departments = connection.execute(
        "SELECT * FROM departments ORDER BY name"
    ).fetchall()

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        department_id = request.form.get("department_id")
        designation = request.form.get("designation", "").strip()

        if not name or not email:
            flash("Name and email are required.", "error")
            connection.close()
            return render_template(
                "employee_form.html",
                departments=departments,
                employee=None,
                page_title="Add Employee"
            )

        try:
            connection.execute("""
                INSERT INTO employees
                (name, email, phone, department_id, designation)
                VALUES (?, ?, ?, ?, ?)
            """, (name, email, phone, department_id or None, designation))

            connection.commit()
            flash("Employee added successfully!", "success")
            connection.close()

            return redirect(url_for("employees"))

        except sqlite3.IntegrityError:
            flash("This email address is already registered.", "error")

    connection.close()

    return render_template(
        "employee_form.html",
        departments=departments,
        employee=None,
        page_title="Add Employee"
    )


# Edit employee
@app.route("/employees/edit/<int:employee_id>", methods=["GET", "POST"])
def edit_employee(employee_id):
    connection = get_db_connection()

    employee = connection.execute(
        "SELECT * FROM employees WHERE id = ?",
        (employee_id,)
    ).fetchone()

    if employee is None:
        connection.close()
        flash("Employee not found.", "error")
        return redirect(url_for("employees"))

    departments = connection.execute(
        "SELECT * FROM departments ORDER BY name"
    ).fetchall()

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        department_id = request.form.get("department_id")
        designation = request.form.get("designation", "").strip()

        if not name or not email:
            flash("Name and email are required.", "error")
            connection.close()
            return redirect(url_for("edit_employee", employee_id=employee_id))

        try:
            connection.execute("""
                UPDATE employees
                SET name = ?, email = ?, phone = ?,
                    department_id = ?, designation = ?
                WHERE id = ?
            """, (
                name, email, phone, department_id or None,
                designation, employee_id
            ))

            connection.commit()
            flash("Employee updated successfully!", "success")
            connection.close()

            return redirect(url_for("employees"))

        except sqlite3.IntegrityError:
            flash("Another employee already uses this email.", "error")

    connection.close()

    return render_template(
        "employee_form.html",
        departments=departments,
        employee=employee,
        page_title="Edit Employee"
    )


# Delete employee
@app.route("/employees/delete/<int:employee_id>", methods=["POST"])
def delete_employee(employee_id):
    connection = get_db_connection()

    connection.execute(
        "DELETE FROM employees WHERE id = ?",
        (employee_id,)
    )

    connection.commit()
    connection.close()

    flash("Employee deleted successfully.", "success")

    return redirect(url_for("employees"))


initialize_database()

if __name__ == "__main__":
    app.run(debug=False)
