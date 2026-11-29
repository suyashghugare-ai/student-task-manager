from flask import Flask, render_template, request, redirect, url_for, flash, session
from db_config import get_database_connection

app = Flask(__name__, static_folder='static', static_url_path='/static')

app.secret_key = "Student_Task_Manager"

# LOGIN PAGE
@app.route('/', methods=['GET'])
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        # Demo login credentials for this student project
        if username == 'admin' and password == 'admin123':
            session['logged_in'] = True
            flash('Login successful!', 'success')
            return redirect(url_for('home'))
        flash('Invalid username or password.', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))
    


# =====================================================
# HOME PAGE
# =====================================================

@app.route('/dashboard')
def home():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

     # Total students
    cursor.execute("SELECT COUNT(*) AS total FROM students")
    total_students = cursor.fetchone()['total']

    # Total tasks
    cursor.execute("SELECT COUNT(*) AS total FROM tasks")
    total_tasks = cursor.fetchone()['total']

    # Total attendance
    cursor.execute("SELECT COUNT(*) AS total FROM attendance")
    total_attendance = cursor.fetchone()['total']

    # Total assignments
    cursor.execute("SELECT COUNT(*) AS total FROM tasks")
    total_assignments = cursor.fetchone()['total']

    cursor.close()
    connection.close()

    return render_template(
        'index.html',
        total_students=total_students,
        total_tasks=total_tasks,
        total_attendance=total_attendance,
        total_assignments=total_assignments
    )


# =====================================================
# ADD STUDENT
# =====================================================

@app.route('/add_student/', methods=['GET', 'POST'])
def add_student():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    if request.method == 'POST':

        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']

        connection = get_database_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO students
            (
                first_name,
                last_name,
                gender,
                mobile_number,
                email,
                course_name,
                admission_date
            )
            VALUES (%s, %s, %s, %s, %s, %s, CURDATE())
        """

        values = (
            first_name,
            last_name,
            gender,
            mobile_number,
            email,
            course_name
        )

        try:

            cursor.execute(query, values)
            connection.commit()

            flash("Student added successfully!", "success")

        except Exception as e:

            connection.rollback()
            flash(f"Error adding student: {e}", "danger")

        finally:

            cursor.close()
            connection.close()

        return redirect(url_for('students'))

    return render_template('add_student.html')


# =====================================================
# STUDENTS LIST
# =====================================================

@app.route('/students')
def students():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT *
        FROM students
        ORDER BY student_id DESC
    """

    cursor.execute(query)

    student_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'students.html',
        students=student_list
    )



# =====================================================
# EDIT STUDENT
# =====================================================

@app.route('/edit_student/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == 'POST':

        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']

        query = """
            UPDATE students
            SET first_name = %s,
                last_name = %s,
                gender = %s,
                mobile_number = %s,
                email = %s,
                course_name = %s
            WHERE student_id = %s
        """

        values = (
            first_name,
            last_name,
            gender,
            mobile_number,
            email,
            course_name,
            student_id
        )

        try:
            cursor.execute(query, values)
            connection.commit()
            flash("Student updated successfully!", "success")

        except Exception as e:
            connection.rollback()
            flash(f"Error updating student: {e}", "danger")

        finally:
            cursor.close()
            connection.close()

        return redirect(url_for('students'))

    # Fetch student details
    cursor.execute(
        "SELECT * FROM students WHERE student_id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    if student is None:
        flash("Student not found!", "danger")
        return redirect(url_for('students'))

    return render_template('edit_student.html', student=student)



# =====================================================
# DELETE STUDENT
# =====================================================

@app.route('/delete_student/<int:student_id>')
def delete_student(student_id):

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    connection = get_database_connection()
    cursor = connection.cursor()

    query = """
        DELETE FROM students
        WHERE student_id = %s
    """

    try:

        cursor.execute(query, (student_id,))
        connection.commit()

        flash("Student deleted successfully!", "success")

    except Exception as e:

        connection.rollback()
        flash(f"Error deleting student: {e}", "danger")

    finally:

        cursor.close()
        connection.close()

    return redirect(url_for('students'))


# =====================================================
# ATTENDANCE
# =====================================================

@app.route('/attendance', methods=['GET', 'POST'])
def attendance():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    if request.method == 'POST':

        student_id = request.form['student_id']
        attendance_date = request.form['attendance_date']
        attendance_status = request.form['attendance_status']
        remarks = request.form['remarks']

        connection = get_database_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO attendance
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
            VALUES (%s, %s, %s, %s)
        """

        values = (
            student_id,
            attendance_date,
            attendance_status,
            remarks
        )

        try:

            cursor.execute(query, values)
            connection.commit()

            flash("Attendance recorded successfully!", "success")

        except Exception as e:

            connection.rollback()
            flash(f"Error recording attendance: {e}", "danger")

        finally:

            cursor.close()
            connection.close()

        return redirect(url_for('attendance'))

    # Fetch students for dropdown
    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM students
        ORDER BY first_name ASC
    """)

    student_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'attendance.html',
        students=student_list
    )


# =====================================================
# ATTENDANCE REPORT
# =====================================================

@app.route('/attendance_report')
def attendance_report():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT
        attendance.attendance_id,
        students.first_name,
        students.last_name,
        students.course_name,
        attendance.attendance_date,
        attendance.attendance_status,
        attendance.remark

    FROM attendance

    INNER JOIN students
        ON attendance.student_id = students.student_id

    ORDER BY attendance.attendance_id DESC
    """

    cursor.execute(query)

    attendance_records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'attendance_report.html',
        attendance_records=attendance_records
    )


# =====================================================
# ADD TASK
# =====================================================

@app.route('/add_task', methods=['GET', 'POST'])
def add_task():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    if request.method == 'POST':

        task_name = request.form['task_name']
        task_description = request.form['task_description']
        due_date = request.form['due_date']
        maximum_marks = request.form['maximum_marks']

        connection = get_database_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO tasks
            (
                task_name,
                task_description,
                due_date,
                maximum_marks
            )
            VALUES (%s, %s, %s, %s)
        """

        values = (
            task_name,
            task_description,
            due_date,
            maximum_marks
        )

        try:

            cursor.execute(query, values)
            connection.commit()

            flash("Task added successfully!", "success")

        except Exception as e:

            connection.rollback()
            flash(f"Error adding task: {e}", "danger")

        finally:

            cursor.close()
            connection.close()

        return redirect(url_for('tasks'))

    return render_template('add_task.html')


# =====================================================
# TASK LIST
# =====================================================

@app.route('/tasks')
def tasks():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT *
        FROM tasks
        ORDER BY task_id DESC
    """

    cursor.execute(query)

    task_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'tasks.html',
        task_records=task_list
    )


# =====================================================
# ASSIGN TASK TO STUDENT
# =====================================================

@app.route('/assign_task', methods=['GET', 'POST'])
def assign_task():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == 'POST':

        student_id = request.form['student_id']
        task_id = request.form['task_id']
        submission_status = request.form['submission_status']
        marks_obtained = request.form['marks_obtained']
        remarks = request.form['remarks']

        query = """
            INSERT INTO student_tasks
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks,
                submission_date
            )
            VALUES (%s, %s, %s, %s, %s, CURDATE())
        """

        values = (
            student_id,
            task_id,
            submission_status,
            marks_obtained,
            remarks
        )

        try:

            cursor.execute(query, values)
            connection.commit()

            flash("Task assigned successfully!", "success")

        except Exception as e:

            connection.rollback()
            flash(f"Error assigning task: {e}", "danger")

        finally:

            cursor.close()
            connection.close()

        return redirect(url_for('student_tasks'))

    # Fetch students
    cursor.execute("""
        SELECT *
        FROM students
        ORDER BY first_name ASC
    """)

    students_list = cursor.fetchall()

    # Fetch tasks
    cursor.execute("""
        SELECT *
        FROM tasks
        ORDER BY task_id DESC
    """)

    tasks_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'assign_task.html',
        students=students_list,
        tasks=tasks_list
    )


# =====================================================
# STUDENT TASK REPORT
# =====================================================

@app.route('/student_tasks')
def student_tasks():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            student_tasks.student_task_id,
            student_tasks.submission_status,
            student_tasks.marks_obtained,
            student_tasks.submission_date,
            student_tasks.remarks,

            students.first_name,
            students.last_name,
            students.course_name,

            tasks.task_name,
            tasks.maximum_marks,
            tasks.due_date

        FROM student_tasks

        INNER JOIN students
            ON student_tasks.student_id = students.student_id

        INNER JOIN tasks
            ON student_tasks.task_id = tasks.task_id

        ORDER BY student_tasks.student_task_id DESC
    """

    cursor.execute(query)
    task_records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'student_tasks.html',
        task_records=task_records
    )

# Performance report
@app.route('/performance_report')
def student_performance_summary():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    connection = get_database_connection()

    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT 
            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name,
            COUNT(student_tasks.student_task_id) AS total_tasks,
            SUM(student_tasks.marks_obtained) AS total_marks,
            AVG(student_tasks.marks_obtained) AS average_marks,
            SUM(
                CASE
                    WHEN student_tasks.submission_status = 'Submitted'
                    THEN 1
                    ELSE 0
                END
            ) AS submitted_tasks

        FROM students

        LEFT JOIN student_tasks
            ON students.student_id = student_tasks.student_id

        GROUP BY
            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name

        ORDER BY total_marks DESC
    """

    cursor.execute(query)

    # Fetch report data
    performance_records = cursor.fetchall()

    cursor.close()
    connection.close()

    # Load report page
    return render_template(
        'performance_report.html',
        performance_records=performance_records
    )


# ATTENDANCE SUMMARY

@app.route('/attendance_summary')
def attendance_summary():

    if not session.get('logged_in'):
        return redirect(url_for('login'))

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            attendance_date,
            COUNT(*) AS total_records,
            SUM(CASE WHEN attendance_status = 'Present' THEN 1 ELSE 0 END) AS total_present,
            SUM(CASE WHEN attendance_status = 'Absent' THEN 1 ELSE 0 END) AS total_absent,
            SUM(CASE WHEN attendance_status = 'Leave' THEN 1 ELSE 0 END) AS total_leave
        FROM attendance
        GROUP BY attendance_date
        ORDER BY attendance_date DESC
    """

    cursor.execute(query)
    attendance_summary_records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'attendance_summary.html',
        attendance_summary_records=attendance_summary_records
    )

           
if __name__ == '__main__':
    app.run(debug=True)