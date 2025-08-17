Job Management System
A simple and efficient web application for tracking and managing jobs, built with Python, Flask, and SQLite. The front-end is designed with HTML, CSS, and Bootstrap for a clean and responsive user experience.

✨ Features
Create, Read, Update, Delete (CRUD) Jobs: Easily add, view, edit, and remove job entries.

Persistent Storage: All job data is reliably stored in a local SQLite database.

Responsive UI: The user interface, built with Bootstrap, is fully responsive and works seamlessly on desktops, tablets, and mobile devices.

Lightweight Backend: A minimal and fast backend powered by the Flask web framework.

Easy to Set Up: Get the application running in just a few simple steps.

🛠️ Technologies Used
Backend: Python, Flask

Database: SQLite

Frontend: HTML, CSS, Bootstrap 5

Environment: venv (recommended)

🚀 Getting Started
Follow these instructions to get a copy of the project up and running on your local machine.

Prerequisites
Make sure you have Python 3 and pip installed on your system. You can check by running:

python --version
pip --version

Installation
Clone the repository:

git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

Create and activate a virtual environment (recommended):

Windows:

python -m venv venv
.\venv\Scripts\activate

macOS / Linux:

python3 -m venv venv
source venv/bin/activate

Install the required packages:

pip install -r requirements.txt

(Note: You will need to create a requirements.txt file by running pip freeze > requirements.txt in your activated environment after installing Flask).

Initialize the database:
Run the application once to create the jobs.db SQLite database file.

python app.py

(Or, if you have a separate database initialization script, provide instructions for it here).

Running the Application
Start the Flask server:

python app.py

Open your web browser and navigate to:

http://127.0.0.1:5000

You should now see the Job Management System running!

Usage
View all jobs: The homepage displays a list of all current jobs.

Add a new job: Click the "Add Job" button and fill out the form.

Edit a job: Click the "Edit" button next to any job to modify its details.

Delete a job: Click the "Delete" button to permanently remove a job from the list.
