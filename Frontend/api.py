"""All communication with the FastAPI backend lives here."""
import os

import requests
import streamlit as st

BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")
TIMEOUT = 8


class APIError(Exception):
    def __init__(self, message, status=None):
        super().__init__(message)
        self.status = status


def _error_message(response):
    status = response.status_code
    try:
        detail = response.json().get("detail")
    except (ValueError, AttributeError):
        detail = None

    if status == 422 and isinstance(detail, list):
        problems = [
            f"{e.get('loc', ['field'])[-1]}: {e.get('msg', 'invalid value')}"
            for e in detail
        ]
        return "Please check your input. " + "; ".join(problems)
    if status >= 500:
        return "The server hit an error. Check the FastAPI terminal for details."

    text = str(detail or "")
    lower = text.lower()
    if "exist" in lower or "registered" in lower or "duplicate" in lower:
        if "email" in lower:
            return "Email already exists."
        if "id" in lower:
            return "Student ID already exists."
    if status == 404:
        return "Student not found."
    return text or f"Request failed (HTTP {status})."


def _request(method, path, **kwargs):
    try:
        response = requests.request(method, BASE_URL + path, timeout=TIMEOUT, **kwargs)
    except requests.Timeout:
        raise APIError("The server took too long to respond. Please try again.")
    except requests.RequestException:
        raise APIError(f"Backend server is unavailable at {BASE_URL}.")

    if not response.ok:
        raise APIError(_error_message(response), response.status_code)
    if not response.content:
        return None
    try:
        return response.json()
    except ValueError:
        raise APIError("The server sent a response that is not valid JSON.")


def _as_list(data):
    """Accept a plain list, or a list wrapped in a dictionary."""
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for key in ("students", "data", "items", "results"):
            if isinstance(data.get(key), list):
                return data[key]
    raise APIError("Unexpected response format from GET /students.")


@st.cache_data(ttl=30, show_spinner=False)
def get_students(course=None, sort_by="id", order="asc", page=1, limit=10):
    params = {"sort_by": sort_by, "order": order, "page": page, "limit": limit}
    if course:
        params["course"] = course
    try:
        return _as_list(_request("GET", "/students", params=params))
    except APIError as error:
        if error.status == 404:  # some APIs return 404 for "no students"
            return []
        raise


def get_all_students():
    """Walk through every page. Falls back to a smaller limit if 100 is rejected."""
    for limit in (100, 10):
        students, seen, page = [], set(), 1
        try:
            while True:
                batch = get_students(page=page, limit=limit)
                new = [s for s in batch if s["id"] not in seen]
                if not new:
                    return students
                students += new
                seen.update(s["id"] for s in new)
                page += 1
        except APIError as error:
            if error.status != 422 or limit == 10:
                raise


@st.cache_data(ttl=30, show_spinner=False)
def get_student(student_id):
    data = _request("GET", f"/students/{student_id}")
    if isinstance(data, dict):
        data = data.get("student") or data.get("data") or data
    if not isinstance(data, dict) or "name" not in data:
        raise APIError("Student not found.", 404)
    return {"id": student_id, **data}


def create_student(student):
    _request("POST", "/students", json=student)
    st.cache_data.clear()


def update_student(student_id, changes):
    _request("PUT", f"/students/{student_id}", json=changes)
    st.cache_data.clear()


def delete_student(student_id):
    _request("DELETE", f"/students/{student_id}")
    st.cache_data.clear()
