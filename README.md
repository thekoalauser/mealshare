MealShare – Full-Stack Web Application

MealShare is a full-stack web application designed to facilitate meal sharing and coordination within a campus community. The platform allows users to create, browse, and manage meal offerings while handling user authentication, database persistence, and dynamic UI updates.

This repository represents my personal version of the project, maintained independently from the original team repository. I use this version to document my individual contributions and to continue improving the application beyond the scope of the course.

--------------------------------------------------

TECH STACK

Backend: Django, Python
Frontend: HTML, CSS, JavaScript
Database: PostgreSQL
Deployment: Heroku
Authentication: Django Authentication
Configuration: Environment variables (no secrets committed)

---------------------------------------------------

RUNNING THE APPLICATION LOCALLY

Prerequisites:
- Python 3.x
- PostgreSQL
- Virtual environment support (venv recommended)

Setup steps:

1. Clone the repository:
   git clone https://github.com/thekoalauser/mealshare.git
   cd mealshare

2. Create and activate a virtual environment:
   python -m venv .venv

   On Windows:
   .venv\Scripts\activate

   On macOS/Linux:
   source .venv/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

4. Create a .env file using the provided template:
   Copy .env.example to .env and fill in required values
   (database URL, secret key, etc.)

5. Run database migrations:
   python manage.py migrate

6. Start the development server:
   python manage.py runserver

The application will be available at:
http://127.0.0.1:8000

--------------------------------------------------

DEPLOYMENT

The application is deployed using Heroku. All sensitive configuration is managed through Heroku Config Vars rather than committed files, ensuring credentials are never exposed in version control.

--------------------------------------------------

MY CONTRIBUTIONS

In this version of the project, I focused on:

- Implementing backend functionality using Django
- Designing and normalizing the database schema
- Developing core application workflows and view logic
- Integrating frontend templates with backend data
- Debugging deployment and environment configuration issues
- Improving documentation, project structure, and maintainability

This repository is actively maintained as a portfolio project, and I continue to iterate on features and code quality.

--------------------------------------------------

NOTES

Sensitive credentials are intentionally excluded from this repository. An .env.example file is provided to document required environment variables for local development.
EOF
