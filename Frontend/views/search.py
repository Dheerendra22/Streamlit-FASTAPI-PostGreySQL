import streamlit as st

import api
import ui


def render():
    with st.form("search"):
        student_id = st.number_input("Student ID", min_value=1, value=None, step=1)
        submitted = st.form_submit_button("Search", type="primary")
    if submitted:
        if student_id is None:
            st.warning("Enter a student ID.")
        else:
            ui.student_card(api.get_student(int(student_id)))
