import streamlit as st

import api
import ui


def render():
    students = api.get_all_students()
    if not students:
        st.info("No students yet. Open Add Student to create the first record.")
        return

    courses = sorted({s["course"] for s in students if s.get("course")})
    marks = [s["marks"] for s in students if s.get("marks") is not None]
    cols = st.columns(4)
    cols[0].metric("Total students", len(students))
    cols[1].metric("Courses", len(courses))
    cols[2].metric("Average marks", f"{sum(marks) / len(marks):.1f}" if marks else "–")
    cols[3].metric("Highest marks", max(marks) if marks else "–")
    st.caption("Available courses: " + (", ".join(courses) or "none"))

    st.subheader("Recent students")
    ui.table(sorted(students, key=lambda s: s["id"], reverse=True)[:5])
