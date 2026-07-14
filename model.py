# Phần 1: Báo cáo lỗi cấu hình

# Lỗi 1: Quan hệ 1 - N (Department ↔ Student)

# vị trí lỗi: students = relationship("Student", back_populates="department_id")

# Code trỏ sai mục tiêu, phải trỏ vào department chứ ko phải department_id

# Cần sửa thành students = relationship("Student", back_populates="department")

# Lỗi 2: Quan hệ 1 - 1 (Student ↔ Profile)

# vị trí lỗi: profile = relationship("Profile", back_populates="student"), 
# student_id = Column(Integer, ForeignKey("students.id"))

# Lỗi 1: profile ko dùng uselist = False
# Lỗi 2: khóa ngoại ko có unique= True

# Sửa : profile = relationship("profile", back_populates="student", uselist = False),
# student_id = Column(Integer, ForeignKey("students.id"), unique = True)

# Lỗi 3: Quan hệ N - N (Student ↔ Course)

# Vị trí lỗi: courses = relationship("Course",back_populates="students"), 
# students = relationship("Student",back_populates="courses")

# Quan hệ Many-to-Many bắt buộc phải khai báo bảng trung gian.

# Cần sửa: courses = relationship("Course",secondary=student_course,back_populates="students"), 
# students = relationship("Student",secondary=student_course,back_populates="courses")



from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

student_course = Table(
    "student_course",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    # Quan hệ 1-N
    students = relationship(
        "Student",
        back_populates="department"
    )


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)

    department_id = Column(
        Integer,
        ForeignKey("departments.id")
    )

    department = relationship(
        "Department",
        back_populates="students"
    )

    profile = relationship(
        "Profile",
        back_populates="student",
        uselist=False
    )

    courses = relationship(
        "Course",
        secondary=student_course,
        back_populates="students"
    )


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        unique=True
    )

    student = relationship(
        "Student",
        back_populates="profile"
    )


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)

    # Quan hệ N-N
    students = relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )