# Student Management System

A web-based Student Management System developed using **Python, Django, PostgreSQL, HTML, CSS and Bootstrap**.

This application helps educational institutions manage student information and academic records through a centralized web interface.

## Features

- **Dashboard:** View student and academic information.
- **Student Management:** Add, view, update and delete student records.
- **Course Management:** Manage available courses.
- **Enrollment Management:** Enroll students in courses.
- **Marks Management:** Add, view and manage student marks.
- **Attendance Management:** Record and manage student attendance.
- **Authentication:** Login and logout functionality.
- **Search:** Search student records.

## Project Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.jpeg)

### Student Management
![Student Management](screenshots/students.jpeg)

### Course Management
![Course Management](screenshots/courses.jpeg)

### Enrollment Management
![Enrollment Management](screenshots/enrollments.jpeg)

### Marks Management
![Marks Management](screenshots/marks.jpeg)

### Attendance Management
![Attendance Management](screenshots/attendance.jpeg)

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| PostgreSQL | Database |
| HTML5 | Page structure |
| CSS3 | Styling |
| Bootstrap 5 | Responsive UI |
| Git & GitHub | Version control |

## Project Structure

```text
StudentManagementSystem/
│
├── student_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── students/
│   ├── migrations/
│   ├── static/
│   │   └── students/css/
│   │       └── style.css
│   ├── templates/
│   │   └── students/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── .env.example
├── .gitignore
├── manage.py
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Anirudha4900/Student-Management-System.git
```

### 2. Navigate to the project folder

```bash
cd Student-Management-System
```

### 3. Create a virtual environment

```bash
python -m venv myenv
```

### 4. Activate the virtual environment

Windows:

```bash
myenv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure your own values:

```env
SECRET_KEY=your_django_secret_key

DB_NAME=your_database_name
DB_USER=your_postgresql_username
DB_PASSWORD=your_postgresql_password
DB_HOST=localhost
DB_PORT=5432
```

Create the PostgreSQL database before running migrations.

**Note:** Never upload your actual `.env` file or database credentials to GitHub.

### 7. Apply database migrations

```bash
python manage.py migrate
```

### 8. Create an admin account

```bash
python manage.py createsuperuser
```

### 9. Run the development server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## Database

PostgreSQL is used as the relational database for storing student and academic information.

## Version Control

Git and GitHub are used to manage source code and track project changes.

**GitHub Repository:**  
https://github.com/Anirudha4900/Student-Management-System

## Author

**Anirudha Kamble**

BE – Computer Science and Engineering

Interested in Python Full Stack Development and Artificial Intelligence.