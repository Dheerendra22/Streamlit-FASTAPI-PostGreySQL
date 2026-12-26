import streamlit as st

from api import APIError, BASE_URL
from views import add, dashboard, delete, search, students, update

st.set_page_config(page_title="Student Management", page_icon="🎓", layout="wide")
st.markdown(
    """<style>
    .block-container {max-width: 1050px; padding-top: 3rem;}
    [data-testid="stSidebar"] {border-right: 1px solid #DDE2EA;}
    [data-testid="stMetric"], .card {background: #fff; border: 1px solid #DDE2EA;
        border-radius: 8px; padding: 1rem 1.25rem;}
    .card {border-left: 4px solid #2457C5; margin-bottom: 1rem;}
    .card h3 {margin: 0; padding: 0;}
    .card dl {display: grid; grid-template-columns: 90px 1fr; gap: .4rem; margin: 0;}
    .card dt {color: #5B667A;}
    .card dd {margin: 0; overflow-wrap: anywhere;}
    .muted {color: #5B667A;}
    </style>""",
    unsafe_allow_html=True,
)

page = st.navigation([
    st.Page(dashboard.render, title="Dashboard", url_path="dashboard", default=True),
    st.Page(students.render, title="View Students", url_path="students"),
    st.Page(add.render, title="Add Student", url_path="add"),
    st.Page(search.render, title="Search Student", url_path="search"),
    st.Page(update.render, title="Update Student", url_path="update"),
    st.Page(delete.render, title="Delete Student", url_path="delete"),
])
st.sidebar.caption(f"API: {BASE_URL}")

st.title(page.title)
try:
    page.run()
except APIError as error:
    st.error(str(error))
