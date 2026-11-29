-- ==========================================
-- STUDENT TASK MANAGER DATABASE
-- ==========================================

CREATE DATABASE IF NOT EXISTS student_task_manager;

USE student_task_manager;

CREATE TABLE IF NOT EXISTS student_tasks (
    student_task_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    task_id INT NOT NULL,
    submission_status VARCHAR(30) NOT NULL DEFAULT 'Pending',
    marks_obtained INT DEFAULT NULL,
    remarks TEXT,
    submission_date DATE DEFAULT NULL,

    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
        ON DELETE CASCADE,

    FOREIGN KEY (task_id)
        REFERENCES tasks(task_id)
        ON DELETE CASCADE
);


-- ==========================================
-- INSERT STUDENT RECORDS
-- ==========================================

INSERT INTO students
(first_name, last_name, gender, mobile_number, email, course_name, admission_date)
VALUES
('Pranav', 'Patil', 'Male', '9877545645', 'pranav@test.com', 'Python', CURDATE()),
('Rushi', 'Pawar', 'Male', '9568775645', 'rushi@test.com', 'Python', CURDATE()),
('Sanjay', 'Patil', 'Male', '9877975645', 'sanjay@test.com', 'Python', CURDATE()),
('Yash', 'Dhotre', 'Male', '9817775645', 'yash@test.com', 'Python', CURDATE()),
('Suyash', 'Ghugare', 'Male', '12351525522', 'suyash@test.com', 'Python', CURDATE());


-- ==========================================
-- 2. ATTENDANCE TABLE
-- ==========================================

CREATE TABLE IF NOT EXISTS attendance
(
    attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    attendance_status VARCHAR(20) NOT NULL,
    remark TEXT,

    FOREIGN KEY (student_id)
    REFERENCES students(student_id)
    ON DELETE CASCADE
);


-- ==========================================
-- INSERT ATTENDANCE RECORDS
-- ==========================================

INSERT INTO attendance
(student_id, attendance_date, attendance_status, remark)
VALUES
(1, CURDATE(), 'Present', 'On Time'),
(2, CURDATE(), 'Absent', 'Did not inform'),
(3, CURDATE(), 'Present', 'On Time'),
(4, CURDATE(), 'Leave', 'Medical Leave'),
(5, CURDATE(), 'Present', 'On Time');


-- ==========================================
-- 3. TASKS TABLE
-- ==========================================

CREATE TABLE IF NOT EXISTS tasks
(
    task_id INT PRIMARY KEY AUTO_INCREMENT,
    task_name VARCHAR(100) NOT NULL,
    due_date DATE,
    maximum_marks INT NOT NULL DEFAULT 100,
    task_description TEXT
);


-- ==========================================
-- INSERT SAMPLE TASKS
-- ==========================================

INSERT INTO tasks
(task_name, due_date, maximum_marks, task_description)
VALUES
('Python Assignment 1', DATE_ADD(CURDATE(), INTERVAL 7 DAY), 100, 'Basic Python programming assignment'),
('HTML Assignment', DATE_ADD(CURDATE(), INTERVAL 10 DAY), 50, 'Create a basic webpage using HTML'),
('Database Assignment', DATE_ADD(CURDATE(), INTERVAL 15 DAY), 100, 'SQL queries and database operations');


-- ==========================================
-- 4. STUDENT TASKS TABLE
-- ==========================================

CREATE TABLE IF NOT EXISTS student_tasks
(
    student_task_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    task_id INT NOT NULL,
    marks_obtained INT,
    submission_date DATE,
    submission_status VARCHAR(50),
    remarks TEXT,

    FOREIGN KEY (student_id)
    REFERENCES students(student_id)
    ON DELETE CASCADE,

    FOREIGN KEY (task_id)
    REFERENCES tasks(task_id)
    ON DELETE CASCADE
);


-- ==========================================
-- INSERT SAMPLE STUDENT TASK RECORDS
-- ==========================================

INSERT INTO student_tasks
(student_id, task_id, marks_obtained, submission_date, submission_status, remarks)
VALUES
(1, 1, 85, CURDATE(), 'Submitted', 'Good work'),
(2, 1, NULL, NULL, 'Pending', 'Not submitted yet'),
(3, 1, 95, CURDATE(), 'Submitted', 'Excellent work'),
(4, 2, 40, CURDATE(), 'Submitted', 'Good'),
(5, 2, NULL, NULL, 'Pending', 'Pending submission');


-- ==========================================
-- DISPLAY TABLES
-- ==========================================

SHOW TABLES;


-- ==========================================
-- DISPLAY STUDENTS
-- ==========================================

SELECT * FROM students;


-- ==========================================
-- DISPLAY ATTENDANCE
-- ==========================================

SELECT * FROM attendance;


-- ==========================================
-- DISPLAY ATTENDANCE WITH STUDENT DETAILS
-- ==========================================

SELECT
    a.attendance_id,
    a.student_id,
    s.first_name,
    s.last_name,
    s.course_name,
    a.attendance_date,
    a.attendance_status,
    a.remark
FROM attendance a
JOIN students s
ON a.student_id = s.student_id
ORDER BY a.attendance_date DESC;


-- ==========================================
-- DISPLAY TASKS
-- ==========================================

SELECT * FROM tasks;


-- ==========================================
-- DISPLAY STUDENT TASKS
-- ==========================================

SELECT
    st.student_task_id,
    s.first_name,
    s.last_name,
    t.task_name,
    t.maximum_marks,
    st.marks_obtained,
    st.submission_date,
    st.submission_status,
    st.remarks
FROM student_tasks st
JOIN students s
ON st.student_id = s.student_id
JOIN tasks t
ON st.task_id = t.task_id;


-- ==========================================
-- DESCRIBE TABLES
-- ==========================================

DESCRIBE students;
DESCRIBE attendance;
DESCRIBE tasks;
DESCRIBE student_tasks;


-- ==========================================
-- FINAL TABLE CHECK
-- ==========================================

SHOW TABLES;
DESCRIBE tasks;