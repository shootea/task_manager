# 🗂️ Task Manager API – FastAPI + JWT

A secure and user-focused Task Manager REST API built with **FastAPI**, **SQLAlchemy**, and **JWT-based authentication**.

Designed to help users efficiently manage personal tasks, this API includes authentication, role support, and task CRUD operations with filtering and pagination — all wrapped in clean, scalable architecture.

---

## 🚀 Core Features

### 🔐 Authentication & Authorization
- Register and log in users securely
- JWT-based token authentication
- Password hashing with `passlib`
- Role support (`user`, `admin`) stored in DB and encoded in tokens

### ✅ Task Operations
- Users can:
  - Create tasks
  - View their own task list
  - Update or delete individual tasks
- Each task is associated with the user who created it

### 🎯 Smart Filtering & Pagination
- Filter tasks by fields like `title` or `status`
- Easily paginate large task lists using `limit` and `offset`

### 💡 Clean Validation & Error Handling
- All input and output validated via **Pydantic**
- Clear, user-friendly error responses

---

## 🧠 Tech Stack

- **FastAPI** – High-performance backend framework
- **SQLAlchemy** – ORM for seamless DB interaction
- **MySQL / SQLite** – Database options
- **JWT** – Token-based authentication
- **Pydantic** – For validation and serialization
- **Uvicorn** – Lightning-fast ASGI server

---

## 📁 Project Structure

project/
├── app/
│ ├── main.py
│ ├── models/
│ ├── schemas/
│ ├── routers/
│ ├── database.py
│ ├── auth.py
│ └── utils.py
├── requirements.txt
└── README.md

---

## ⚙️ Getting Started

### Run the project locally

```bash
# 1. Clone the repository
git clone https://github.com/your-username/task-manager-api.git
cd task-manager-api

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the development server
uvicorn app.main:app --reload
📲 Authentication Flow
Register via /signup

Log in at /login to receive JWT token

Use Authorization: Bearer <token> in headers for protected routes

📪 API Endpoints Summary
Method	Endpoint	Purpose
POST	/signup	Create a new user account
POST	/login	Log in and receive access token
GET	/tasks/	Get list of tasks (with filters)
POST	/tasks/	Create a new task
PUT	/tasks/{id}	Update an existing task
DELETE	/tasks/{id}	Delete a task by ID

💻 Example API Usage (cURL)
Login
curl -X POST http://localhost:8000/login \
-H "Content-Type: application/x-www-form-urlencoded" \
-d "username=shruti&password=1234"

Create a Task
curl -X POST http://localhost:8000/tasks/ \
-H "Authorization: Bearer <your_token>" \
-H "Content-Type: application/json" \
-d '{"title": "Learn FastAPI", "description": "Build Task Manager API"}'


🌱 Future Enhancements
This project lays a strong foundation and offers great opportunities for enhancement, such as:

Adding admin-only routes for more granular control

Implementing full role-based access restrictions

Extending task fields (e.g., due date, priority, tags)

Integrating reminders, notifications, or scheduler

Creating a frontend dashboard or mobile app

👩‍💻 Author
Shruti Pawar