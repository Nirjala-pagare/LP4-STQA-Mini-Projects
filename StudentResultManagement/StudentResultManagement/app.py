
import streamlit as st
import pandas as pd
from logic import calculate_grade

# ---------------------------------
# 1. Page configuration
# ---------------------------------
st.set_page_config(
    page_title="Student Result Management System",
    page_icon="🎓",
    layout="wide"
)

# ---------------------------------
# 2. Application heading
# ---------------------------------
st.title("🎓 Student Result Management System")
st.write("Enter student details and marks to calculate the result.")

st.divider()

# ---------------------------------
# 3. Store results during the session
# ---------------------------------
if "results" not in st.session_state:
    st.session_state.results = []

# ---------------------------------
# 4. Function to calculate grade
# ---------------------------------
# '''def calculate_grade(percentage):
#     if percentage >= 90:
#         return "A+"
#     elif percentage >= 80:
#         return "A"
#     elif percentage >= 70:
#         return "B"
#     elif percentage >= 60:
#         return "C"
#     elif percentage >= 40:
#         return "D"
#     else:
#         return "Fail" '''


# ---------------------------------
# 5. Student details form
# ---------------------------------
st.subheader("Enter Student Details")

with st.form("student_form"):

    name = st.text_input("Student Name")
    roll_no = st.text_input("Roll Number")

    st.write("Enter marks for each subject (0 to 100):")

    col1, col2, col3 = st.columns(3)

    with col1:
        python_marks = st.text_input("Python Marks")

    with col2:
        dbms_marks = st.text_input("DBMS Marks")

    with col3:
        software_testing_marks = st.text_input("Software Testing Marks")

    submitted = st.form_submit_button("Calculate and Save Result")

# ---------------------------------
# 6. Validate inputs and calculate
# ---------------------------------
if submitted:

    # Check whether required fields are empty
    if not name.strip() or not roll_no.strip():
        st.error("Student name and roll number are required.")

    # Check whether marks are entered
    elif (
        not python_marks.strip()
        or not dbms_marks.strip()
        or not software_testing_marks.strip()
    ):
        st.error("Please enter marks for all three subjects.")

    else:
        try:
            # Convert marks from text to numbers
            python_marks = float(python_marks)
            dbms_marks = float(dbms_marks)
            software_testing_marks = float(software_testing_marks)

            marks = [
                python_marks,
                dbms_marks,
                software_testing_marks
            ]

            # Check the valid marks range
            if any(mark < 0 or mark > 100 for mark in marks):
                st.error("Marks must be between 0 and 100.")

            # Check that marks are whole numbers
            elif any(not mark.is_integer() for mark in marks):
                st.error("Please enter whole-number marks only.")

            # Check for duplicate roll numbers
            elif any(
                student["Roll Number"].lower() == roll_no.strip().lower()
                for student in st.session_state.results
            ):
                st.error("This roll number already exists.")

            else:
                # Calculate total and percentage
                total = sum(marks)
                percentage = total / 3

                # Calculate grade
                grade = calculate_grade(percentage)

                # Create a student result record
                student_result = {
                    "Student Name": name.strip(),
                    "Roll Number": roll_no.strip(),
                    "Python": int(python_marks),
                    "DBMS": int(dbms_marks),
                    "Software Testing": int(software_testing_marks),
                    "Total": int(total),
                    "Percentage": round(percentage, 2),
                    "Grade": grade
                }

                # Save the record for this session
                st.session_state.results.append(student_result)

                st.success("Student result saved successfully!")

        except ValueError:
            st.error("Marks must contain valid numbers only.")

# ---------------------------------
# 7. Display saved results
# ---------------------------------
st.divider()
st.subheader("Student Results")

if st.session_state.results:

    results_df = pd.DataFrame(st.session_state.results)

    st.dataframe(results_df, use_container_width=True)

    # Display summary information
    total_students = len(st.session_state.results)
    average_percentage = sum(
        student["Percentage"]
        for student in st.session_state.results
    ) / total_students

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Students", total_students)

    with col2:
        st.metric(
            "Average Percentage",
            f"{average_percentage:.2f}%"
        )

    # Button to clear all results
    if st.button("Clear All Results"):
        st.session_state.results = []
        st.rerun()

else:
    st.info("No student results available yet. Add a student using the form above.")
