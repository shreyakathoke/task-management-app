📌 Task Management Application

A full-stack Task Management Application built using Flask (Backend) and React (Frontend) with JWT Authentication and Role-Based Access Control (RBAC).

Manage tasks securely with user roles, authentication, and a clean dashboard interface.
---

🚀 Features
🔐 Authentication

User Registration

User Login

Password hashing using Bcrypt

JWT-based authentication

Protected backend routes
---

👥 Roles
🛡️ Admin

View all tasks

Delete any task

👤 User

Create tasks

View own tasks

Delete own tasks
---

📝 Tasks

Create tasks

View tasks

Delete tasks

Secure API access
---

🛠️ Tech Stack

Backend

Python

Flask

Flask-JWT-Extended

Flask-SQLAlchemy

Flask-Bcrypt

SQLite

Flask-CORS

Frontend

React

Axios

React Router

Bootstrap

📁 Project Structure
task-management-app/
│
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── routes/
│   │   ├── auth.py
│   │   └── tasks.py
│   └── venv/
│
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   ├── components/
│   │   ├── pages/
│   │   └── App.js
│   └── package.json
│
├── screenshots/
│   ├── login.png
│   ├── register.png
│   ├── dashboard.png
│   └── add-task.png
│
└── README.md

⚙️ Backend Setup
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt


Create a .env file:

SECRET_KEY=your_secret_key
JWT_SECRET_KEY=your_jwt_secret


Run the backend server:

python app.py


Backend runs at:

http://localhost:5000

⚙️ Frontend Setup
cd frontend
npm install
npm start
