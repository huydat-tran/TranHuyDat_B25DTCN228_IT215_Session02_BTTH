from fastapi import FastAPI, HTTPException

app = FastAPI()

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000,
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000,
    },
]


@app.get("/health")
def health_check():
    return {"message": "API is running"}


@app.get("/courses")
def courses_check():
    return {"message": "Danh sách các khóa học", "data": courses}


@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    if course_id <= 0:
        raise HTTPException(status_code=400, detail="ID Khóa học không hợp lệ")

    for course in courses:
        if course.get("id") == course_id:
            return {"message": "Tìm thấy khóa học", "data": course}

    raise HTTPException(status_code=400, detail="Không tìm thấy khóa học")
