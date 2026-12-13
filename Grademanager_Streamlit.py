import streamlit as st

st.title("Student Grade Manager")

def get_grade(marks):

    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "E"


if "students" not in st.session_state:
    st.session_state.students = []


name = st.text_input("Student Name")

mark = st.number_input(
    "Student Mark",
    min_value=0,
    max_value=100
)

submitted = st.button("Add Student")


if submitted:

    if not name.strip(): # if name is empty or only whitespace, it is considered as false

        st.error("Please enter a student name")

    else:

        student = {
            "Name": name,
            "Mark": mark,
            "Grade": get_grade(mark)
        }

        st.session_state.students.append(student)

        st.success("Student added successfully")


if st.session_state.students:

    st.subheader("Student Results")

    st.table(st.session_state.students)

    marks = []

    for student in st.session_state.students:
        marks.append(student["Mark"])

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Average", round(average, 2))

    with col2:
        st.metric("Highest", highest)

    with col3:
        st.metric("Lowest", lowest)