# Personal Notes App

A simple personal notes management application built with Flask and SQLAlchemy. Users can register, log in, create notes, edit and delete their notes, and search notes by title.

## Features

- User registration and authentication
- Secure password hashing
- Create, view, edit, and delete notes
- Search notes by title
- User-specific note ownership
- CSRF protection
- Database migrations

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- Flask-Migrate
- SQLite
- HTML, CSS, Bootstrap

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   cd personal_notes
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file and configure the required environment variables.

5. Initialize and upgrade the database:

   ```bash
   flask --app run db upgrade
   ```

6. Run the application:

   ```bash
   flask --app run run
   ```

7. Open `http://127.0.0.1:5000` in your browser.

## Project Structure

```text
personal_notes/
├── app/
│   ├── forms/
│   ├── routes/
│   ├── static/
│   ├── templates/
│   ├── extensions.py
│   ├── models.py
│   └── __init__.py
├── migrations/
├── config.py
├── run.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Future Improvements

- Pagination for notes
- Note categories and tags
- Rich text editing
