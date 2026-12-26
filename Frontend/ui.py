"""Small interface pieces shared by several pages."""
import re
from html import escape

import streamlit as st

COLUMNS = ["id", "name", "age", "email", "course", "marks"]
LABELS = {"id": "ID", "name": "Name", "age": "Age", "email": "Email",
          "course": "Course", "marks": "Marks"}


def flash(message):
    """Keep a success message across the next rerun."""
    st.session_state["flash"] = message


def show_flash():
    if "flash" in st.session_state:
        st.success(st.session_state.pop("flash"))


def table(students):
    rows = [{LABELS[c]: s.get(c) for c in COLUMNS} for s in students]
    st.dataframe(rows, hide_index=True)


def student_card(s):
    safe = {c: escape(str(s.get(c, ""))) for c in COLUMNS}
    st.markdown(
        f"""<div class="card">
        <h3>{safe['name']}</h3>
        <p class="muted">Student ID {safe['id']}</p>
        <dl>
          <dt>Course</dt><dd>{safe['course']}</dd>
          <dt>Marks</dt><dd>{safe['marks']}</dd>
          <dt>Age</dt><dd>{safe['age']}</dd>
          <dt>Email</dt><dd>{safe['email']}</dd>
        </dl></div>""",
        unsafe_allow_html=True,
    )


def student_fields(key, current=None):
    """Inputs shared by the Add and Update forms. Returns the values."""
    s = current or {}
    age = int(s.get("age", 18))
    marks = float(s.get("marks", 0))
    left, right = st.columns(2)
    name = left.text_input("Name", s.get("name", ""), key=f"{key}_name")
    email = right.text_input("Email", s.get("email", ""), key=f"{key}_email")
    course = left.text_input("Course", s.get("course", ""), key=f"{key}_course")
    age = right.number_input("Age", min(1, age), max(120, age), age, key=f"{key}_age")
    marks = left.number_input("Marks", min(0.0, marks), max(100.0, marks), marks,
                              step=1.0, key=f"{key}_marks")
    return {
        "name": name.strip(), "age": int(age), "email": email.strip(),
        "course": course.strip(),
        "marks": int(marks) if marks.is_integer() else marks,
    }


def validate(data):
    errors = []
    if not data["name"]:
        errors.append("Enter a name.")
    if not data["course"]:
        errors.append("Enter a course.")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", data["email"]):
        errors.append("Enter a valid email address.")
    for message in errors:
        st.error(message)
    return not errors
