
# --------------------------------------------------
# 1. IMPORTS
# --------------------------------------------------

from sqlalchemy import func
from sqlalchemy.exc import IntegrityError

from fastapi import FastAPI, HTTPException, Path, Query ,Depends
import json
from sqlalchemy.orm import Session
from Backend.DBCon.con import Student as StudentModel, get_db

from Backend.DBPydantic import Student, StudentUpdate, StudentResponse


# --------------------------------------------------
# 2. DATABASE SESSION
# --------------------------------------------------

# db = SessionLocal()


# --------------------------------------------------
# 3. CREATE FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI()


# --------------------------------------------------
# 4. BASIC GET ENDPOINTS
# --------------------------------------------------

# Root endpoint
# Accepts a name as a query parameter and returns a greeting

@app.get('/')
def greet(name: str):
    return {"message": f"Hello, {name}!"}


# # Simple hello endpoint

# @app.get('/hello')
# def say_hello():
#     return {"hellow guys!"}


# # --------------------------------------------------
# # 5. JSON FILE HANDLING
# # --------------------------------------------------

# # Load student data from the JSON file

# def load_data():
#     with open('dumy.json', 'r') as file:
#         return json.load(file)


# # --------------------------------------------------
# # 6. GET ALL DATA
# # --------------------------------------------------

# # Returns all records stored in the JSON file

# @app.get('/data')
# def get_data():
#     data = load_data()
#     return data


# # --------------------------------------------------
# # 7. GET DATA BY ID
# # --------------------------------------------------

# # Path parameter is used to retrieve a specific record
# # Path(...) makes item_id a required path parameter

# @app.get('/data/{item_id}')
# def get_item(
#     item_id: int = Path(..., description="The ID of the item to retrieve")
# ):
#     data = load_data()

#     # Convert ID to string because JSON keys are strings
#     item = data.get(str(item_id))

#     # Return the record if it exists
#     if item:
#         return {"id": item_id, **item}

#     # Return 404 if the requested ID does not exist
#     raise HTTPException(status_code=404, detail="Item not found")


# # --------------------------------------------------
# # 8. FILTER DATA
# # --------------------------------------------------

# # Query parameter is used to filter students by age
# # Example: /filtered-data?age=20

# @app.get('/filtered-data')
# def get_filtered_data(
#     age: int = Query(None, description="The age to filter data by")
# ):
#     data = load_data()

#     # Select records whose age matches the given age
#     filtered_data = [item for item in data if item['age'] == age]

#     return filtered_data


# # --------------------------------------------------
# # 9. SORT DATA
# # --------------------------------------------------

# # Allowed fields for sorting
# sort_options = ['id', 'name', 'age', 'marks']

# # Allowed sorting orders
# order_options = ['asc', 'desc']


# # Query parameters:
# # sort_by  -> Field used for sorting
# # orderby  -> Ascending or descending order
# #
# # Example: /sorted-data?sort_by=marks&orderby=desc

# @app.get('/sorted-data')
# def get_sorted_data(
#     sort_by: str = Query('id', description="The field to sort data by"),
#     orderby: str = Query('asc', description="The order to sort data by (asc or desc)")
# ):

#     # Validate the sorting field
#     if sort_by not in sort_options:
#         raise HTTPException(
#             status_code=400,
#             detail=f"Invalid sort_by value. Must be one of {sort_options}"
#         )

#     # Validate the sorting order
#     if orderby not in order_options:
#         raise HTTPException(
#             status_code=400,
#             detail=f"Invalid orderby value. Must be one of {order_options}"
#         )

#     data = load_data()

#     # Sort records using the selected field
#     # reverse=True means descending order
#     sorted_data = sorted(
#         data,
#         key=lambda x: x.get(sort_by),
#         reverse=(orderby == 'desc')
#     )

#     return sorted_data


# # --------------------------------------------------
# # 10. PAGINATION
# # --------------------------------------------------

# # Pagination divides records into smaller pages
# #
# # Example: /paginated-data?page=2&limit=5
# # Returns 5 records from the second page

# @app.get('/paginated-data')
# def get_paginated_data(
#     page: int = Query(1, description="The page number to retrieve"),
#     limit: int = Query(10, description="The number of items per page")
# ):

#     data = load_data()

#     # Calculate the starting index of the page
#     start = (page - 1) * limit

#     # Calculate the ending index
#     end = start + limit

#     # Select records between start and end
#     paginated_data = data[start:end]

#     return paginated_data


# # --------------------------------------------------
# # 11. SAVE DATA TO JSON
# # --------------------------------------------------

# # Writes updated data back into the JSON file

# def save_data(data):
#     with open('dumy.json', 'w') as file:
#         json.dump(data, file)


# # --------------------------------------------------
# # 12. ADD NEW DATA
# # --------------------------------------------------

# # POST endpoint used to add a new student record
# # Student is a Pydantic model used for request validation
# # status_code=201 means a new resource has been created

# @app.post('/add-data', status_code=201)
# def add_data(item: Student):

#     # Convert student ID to string for JSON dictionary key
#     item_id = str(item.id)

#     data = load_data()

#     # Check if the student ID already exists
#     if item_id in data:
#         raise HTTPException(
#             status_code=400,
#             detail="Item with this ID already exists"
#         )

#     # Store student data without ID and is_passed fields
#     data[item_id] = item.model_dump(exclude={"is_passed", "id"})

#     # Save updated data to JSON
#     save_data(data)

#     return {
#         "message": "Item added successfully",
#         "item": item.model_dump()
#     }


# # --------------------------------------------------
# # 13. UPDATE EXISTING DATA
# # --------------------------------------------------

# # PUT endpoint used to update a student record
# # item_id is taken from the URL
# # StudentUpdate allows partial updates

# @app.put('/update-data/{item_id}')
# def update_data(
#     item_id: str = Path(..., description="The ID of the item to update"),
#     item: StudentUpdate = None
# ):

#     data = load_data()

#     # Check whether the requested ID exists
#     if item_id not in data:
#         raise HTTPException(status_code=404, detail="Item not found")

#     # Get the existing student record
#     existing_item = data[item_id]

#     # Update only fields provided in the request
#     # exclude_unset=True ignores fields not sent by the user

#     for field, value in item.model_dump(exclude_unset=True).items():
#         existing_item[field] = value

#     # Store the updated record
#     data[item_id] = existing_item

#     # Save changes to JSON
#     save_data(data)

#     return {
#         "message": "Item updated successfully",
#         "item": existing_item
#     }


# # --------------------------------------------------
# # 14. DELETE DATA
# # --------------------------------------------------

# # DELETE endpoint used to remove a student by ID

# @app.delete('/delete-data/{item_id}')
# def delete_data(
#     item_id: str = Path(..., description="The ID of the item to delete")
# ):

#     data = load_data()

#     # Check whether the requested ID exists
#     if item_id not in data:
#         raise HTTPException(status_code=404, detail="Item not found")

#     # Remove the record and store it in deleted_item
#     deleted_item = data.pop(item_id)

#     # Save the remaining records to JSON
#     save_data(data)

#     return {
#         "message": "Item deleted successfully",
#         "item": deleted_item
#     }


# --------------------------------------------------
# 15. DATABASE INTEGRATION (SQLAlchemy)
# --------------------------------------------------

@app.get('/students/{student_id}',response_model=StudentResponse)
def get_student(student_id: int = Path(..., description="The ID of the student to retrieve"), db: Session = Depends(get_db)):   
    student = db.get(StudentModel, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student      

@app.post('/students', response_model=StudentResponse, status_code=201)
def create_student(student: Student, db: Session = Depends(get_db)):
    if db.get(StudentModel, student.id):
        raise HTTPException(status_code=400, detail="Student with this ID already exists")
    db_student = StudentModel(**student.model_dump())
    db.add(db_student)
    try:
        db.commit()
        db.refresh(db_student)
    except IntegrityError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail="student with this email already exists") 
    return db_student

@app.put('/students/{student_id}', response_model=StudentResponse)
def update_student(student_id: int, student_update: StudentUpdate, db: Session = Depends(get_db)):
    db_student = db.get(StudentModel, student_id)
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    for field, value in student_update.model_dump(exclude_unset=True).items():
        setattr(db_student, field, value)
    
    try:
        db.commit()
        db.refresh(db_student)
    except IntegrityError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail="student with this email already exists") 
    return db_student

@app.delete('/students/{student_id}')
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db_student = db.get(StudentModel, student_id)
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    db.delete(db_student)
    db.commit()
    return {"message": "Student deleted successfully"}  

sort_options = ['id', 'name', 'age', 'marks', 'course']
order_options = ['asc', 'desc']

@app.get('/students', response_model=list[StudentResponse])
def get_all_students(
    course: str | None = Query(None, description="Filter students by course"),
    sort_by: str | None = Query(None, description="Sort students by a specific field"),
    order: str | None = Query("asc", description="Sort order: 'asc' or 'desc'"),
    page: int = Query(1, description="Page number for pagination"),
    limit: int = Query(10, description="Number of students per page"),
    db: Session = Depends(get_db)):
    
    students = db.query(StudentModel)
    if sort_by and sort_by not in sort_options:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid sort_by value. Must be one of {sort_options}"
        )
    if order and order not in order_options:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid order value. Must be one of {order_options}"
        )
    if course:
        students = students.filter(func.lower(StudentModel.course) == course.lower())
    if sort_by:
        if order == "desc":
            students = students.order_by(getattr(StudentModel, sort_by).desc())
        else:
            students = students.order_by(getattr(StudentModel, sort_by).asc())
    students = students.offset((page - 1) * limit).limit(limit).all()
    return students