import streamlit as st

import api
import ui


def render():
    ui.show_flash()
    student_id = st.number_input("Student ID", min_value=1, value=None, step=1,
                                 key="update_id")
    if student_id is None:
        st.info("Enter a student ID to load the record.")
        return

    student_id = int(student_id)
    current = api.get_student(student_id)
    with st.form(f"update_{student_id}"):
        data = ui.student_fields(f"update{student_id}", current)
        submitted = st.form_submit_button("Save changes", type="primary")

    if submitted and ui.validate(data):
        if all(current.get(k) == v for k, v in data.items()):
            st.info("Nothing has changed.")
            return
        # The full record is sent, so omitted fields can never be blanked.
        api.update_student(student_id, data)
        ui.flash("Student updated successfully.")
        st.rerun()
