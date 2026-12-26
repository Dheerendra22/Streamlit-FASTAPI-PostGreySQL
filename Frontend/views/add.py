import streamlit as st

import api
import ui


def render():
    ui.show_flash()
    # A new key gives an empty form. It changes only after a successful save.
    version = st.session_state.setdefault("add_version", 0)
    with st.form(f"add_{version}"):
        student_id = st.number_input("Student ID", min_value=1, value=None, step=1,
                                     key=f"add{version}_id")
        data = ui.student_fields(f"add{version}")
        submitted = st.form_submit_button("Add student", type="primary")

    if not submitted:
        return
    if student_id is None:
        st.error("Enter a student ID.")
    if ui.validate(data) and student_id is not None:
        api.create_student({"id": int(student_id), **data})
        ui.flash("Student created successfully.")
        st.session_state["add_version"] += 1
        st.rerun()
