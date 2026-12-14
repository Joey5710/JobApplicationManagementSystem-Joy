Job Application Management System

Project Overview

The Job Application Management System is a web-based application developed using Python and Django. It helps manage job opportunities, companies, job applications, interviews, and system users in one place.

Features

- User registration, login, and logout.
- Secure access to protected pages.
- Company registration and management.
- Job registration and management.
- Edit and delete job listings.
- Track job status (Active or Closed).
- Search jobs by title or company.
- Filter jobs by location.
- Filter jobs by status.
- Dashboard statistics.
- Job application management.
- Interview management.
- User management.

Technologies Used

- Python
- Django
- PostgreSQL
- HTML
- CSS
- Git and GitHub

Installation

1. Clone this repository

git clone https://github.com/Joey5710/JobApplicationManagementSystem-Joy.git

2. Navigate to the project folder

cd JobApplicationSystem

3. Create a virtual environment

python -m venv venv

4. Activate the virtual environment (Windows)

.\venv\Scripts\Activate

5. Install dependencies

python -m pip install django psycopg2-binary python-dotenv

6. Configure environment variables

Create a ".env" file in the project root and configure your own database credentials and Django secret key.

Never upload your ".env" file to GitHub.

7. Run database migrations

python manage.py migrate

8. Start the development server

python manage.py runserver

Open your browser and visit:

"http://127.0.0.1:8000/"

Developer

Joy Jepkurui Koech

Bachelor of Science in Data Science and Analytics

Jomo Kenyatta University of Agriculture and Technology (JKUAT)

Project Purpose

This project demonstrates practical skills in web development, database management, Python programming, authentication, and software development using Django.
## Screenshots

### Dashboard
![Full Job Application Management System Dashboard](screenshots/dashboard_full.png)
### Company Management
![Company Management](screenshots/companies.png)