import streamlit as st

import api
import ui


def first_page():
    st.session_state["page_no"] = 1


def move(step):
    st.session_state["page_no"] += step


def render():
    if st.button("Refresh"):
        st.cache_data.clear()

    courses = sorted({s["course"] for s in api.get_all_students() if s.get("course")})
    c1, c2, c3, c4 = st.columns(4)
    course = c1.selectbox("Course", ["All courses"] + courses, on_change=first_page)
    sort_by = c2.selectbox("Sort by", ["id", "name", "age", "marks", "course"],
                           format_func=ui.LABELS.get, on_change=first_page)
    order = c3.selectbox("Order", ["asc", "desc"], on_change=first_page,
                         format_func={"asc": "Ascending", "desc": "Descending"}.get)
    limit = c4.selectbox("Per page", [5, 10, 20, 50], index=1, on_change=first_page)

    page = st.session_state.setdefault("page_no", 1)
    query = (None if course == "All courses" else course, sort_by, order)
    rows = api.get_students(*query, page, limit)
    following = api.get_students(*query, page + 1, limit) if rows else []

    if rows:
        ui.table(rows)
    else:
        st.info("No students to show on this page.")

    left, middle, right = st.columns([1, 3, 1])
    left.button("Previous", disabled=page == 1, on_click=move, args=(-1,))
    middle.caption(f"Page {page}")
    right.button("Next", disabled=not following or following == rows,
                 on_click=move, args=(1,))
