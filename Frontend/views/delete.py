import streamlit as st

import api
import ui


def render():
    ui.show_flash()
    version = st.session_state.setdefault("delete_version", 0)
    student_id = st.number_input("Student ID", min_value=1, value=None, step=1,
                                 key=f"delete_id_{version}")
    if student_id is None:
        st.info("Enter a student ID to review the record before deleting.")
        return

    student_id = int(student_id)
    ui.student_card(api.get_student(student_id))
    confirmed = st.checkbox("I understand this permanently deletes the student",
                            key=f"confirm_{version}_{student_id}")
    if st.button("Delete student", type="primary", disabled=not confirmed):
        api.delete_student(student_id)
        ui.flash("Student deleted successfully.")
        st.session_state["delete_version"] += 1
        st.rerun()
