import sqlite3

conn = sqlite3.connect("students.db")
conn.execute("PRAGMA foreign_keys = ON;")
cursor = conn.cursor()

def print_table(cursor, table_name):
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    print(f"\nTable: {table_name}")
    print(" | ".join(columns))
    print("-" * 40)

    for row in rows:
        print(" | ".join(str(value) for value in row))

cursor.execute("""
CREATE TABLE IF NOT EXISTS student (
    student_id INT PRIMARY KEY,
    name TEXT NOT NULL,
    age INT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS registered_courses (
    student_id INT,
    course_id INT,
    FOREIGN KEY(student_id) REFERENCES student(student_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS grades (
    student_id INT,
    course_id INT,
    grade REAL,
    FOREIGN KEY(student_id) REFERENCES student(student_id)
)
""")

students = [
    (1, 'Alice', 20),
    (2, 'Bob', 22),
    (3, 'Charlie', 21)
]

cursor.executemany("INSERT INTO student VALUES (?, ?, ?)", students)

registered = [
    (1, 101),
    (1, 102),
    (2, 101),
    (3, 103)
]

cursor.executemany("INSERT INTO registered_courses VALUES (?, ?)", registered)

grades_data = [
    (1, 101, 85),
    (1, 102, 92),
    (2, 101, 78),
    (3, 103, 88)
]

cursor.executemany("INSERT INTO grades VALUES (?, ?, ?)", grades_data)

conn.commit()

print_table(cursor, "student")
print_table(cursor, "registered_courses")
print_table(cursor, "grades")

student_id_input = 1

cursor.execute("""
SELECT student_id, course_id, grade
FROM grades
WHERE student_id = ?
AND grade = (
    SELECT MAX(grade)
    FROM grades
    WHERE student_id = ?
)
""", (student_id_input, student_id_input))

max_result = cursor.fetchone()
print("\nMaximum grade (with course and student ID):")
print(max_result)

cursor.execute("""
SELECT AVG(grade)
FROM grades
WHERE student_id = ?
""", (student_id_input,))

avg_result = cursor.fetchone()
print("\nAverage grade:")
print(avg_result[0])

conn.close()