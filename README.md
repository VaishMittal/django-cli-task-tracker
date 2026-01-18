# Django CLI Task Tracker

## Overview
This project is a simple command-line based task tracker built using Django. As a student, I often track study tasks and assignment deadlines using WhatsApp messages, notebooks, or random notes. Over time, this becomes unorganized and makes it easy to forget deadlines or lose track of pending work.

I built this tool while learning Django to practice working with models, Django ORM, and management commands in a practical way. The application allows managing study tasks directly from the terminal in a structured and reliable manner.

---

## Features
- Add a new study or assignment task with subject and due date  
- List all tasks sorted by due date  
- Mark a task as completed  
- View only upcoming pending tasks to focus on what needs attention next  
- Persistent storage using Django ORM and SQLite  

---

## Tech Stack
- Python  
- Django  
- SQLite (default Django database)  
- Django Management Commands (CLI)  

---

## Installation and Setup
Clone the repository and move into the project directory. Install Django and apply database migrations before running the CLI commands.

git clone <your-repository-link>  
cd task_tracker  
pip install django  
python manage.py makemigrations  
python manage.py migrate  

---

## How to Use (CLI Commands)

Add a new task:  
python manage.py add_task "CN Assignment" CN 2026-01-20  

List all tasks:  
python manage.py list_tasks  

Mark a task as completed:  
python manage.py mark_done 1  

View upcoming pending tasks:  
python manage.py upcoming  

---

## Design Decisions
A CLI-based approach was chosen to keep the application lightweight and avoid unnecessary UI complexity. Django management commands were used instead of a web interface to focus on backend fundamentals. Django ORM was preferred over raw SQL to keep the code clean and readable.

While testing the project, I realized that listing all tasks becomes less useful once some tasks are completed. To improve usability, an `upcoming` command was added to show only relevant pending tasks based on the current date. SQLite was used because it requires no additional setup and works well for a personal task tracker.

---

## Assumptions
- The application is intended for a single user  
- Due dates must be entered in YYYY-MM-DD format  
- The tool is designed for personal study and assignment tracking  

---

## Future Improvements
- Add support for deleting tasks  
- Add filtering for overdue tasks  
- Export tasks to CSV format  
- Add priority levels for tasks  
