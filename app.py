
import streamlit as st
import sqlite3

# Database connection
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT,
    email TEXT
)
""")
conn.commit()

st.title("Student Record Management System")
st.write("Manage Student Records using Python and SQLite3")

menu = st.sidebar.selectbox(
    "Select Operation",
    ["Add Student", "View Students", "Update Student", "Delete Student"]
)

# CREATE
if menu == "Add Student":
    st.header("Add New Student")

    with st.form("add_form"):
        name = st.text_input("Student Name")
        age = st.number_input("Age", min_value=1, max_value=100)
        course = st.text_input("Course")
        email = st.text_input("Email")

        submit = st.form_submit_button("Add Student")

        if submit:
            if name.strip():
                cursor.execute(
                    "INSERT INTO students (name, age, course, email) VALUES (?, ?, ?, ?)",
                    (name, age, course, email)
                )
                conn.commit()
                st.success("Student added successfully!")
            else:
                st.error("Please enter student name.")

# READ
elif menu == "View Students":
    st.header("All Student Records")

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    if data:
        st.dataframe(
            data,
            column_config={
                0: "ID",
                1: "Name",
                2: "Age",
                3: "Course",
                4: "Email"
            }
        )
    else:
        st.info("No student records found.")

# UPDATE
elif menu == "Update Student":
    st.header("Update Student Details")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:
        student_ids = [student[0] for student in students]

        selected_id = st.selectbox("Select Student ID", student_ids)

        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (selected_id,)
        )
        student = cursor.fetchone()

        with st.form("update_form"):
            name = st.text_input("Name", value=student[1])
            age = st.number_input(
                "Age", min_value=1, max_value=100,
                value=student[2]
            )
            course = st.text_input("Course", value=student[3])
            email = st.text_input("Email", value=student[4])

            update = st.form_submit_button("Update Student")

            if update:
                cursor.execute("""
                    UPDATE students
                    SET name=?, age=?, course=?, email=?
                    WHERE id=?
                """, (name, age, course, email, selected_id))

                conn.commit()
                st.success("Student updated successfully!")
                st.rerun()
    else:
        st.info("No records available to update.")

# DELETE
elif menu == "Delete Student":
    st.header("Delete Student Record")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:
        student_ids = [student[0] for student in students]

        selected_id = st.selectbox("Select Student ID", student_ids)

        student = next(s for s in students if s[0] == selected_id)

        st.write("Student Name:", student[1])
        st.write("Course:", student[3])

        if st.button("Delete Student"):
            cursor.execute(
                "DELETE FROM students WHERE id=?",
                (selected_id,)
            )
            conn.commit()
            st.success("Student deleted successfully!")
            st.rerun()
    else:
        st.info("No records available to delete.")

conn.close()





















