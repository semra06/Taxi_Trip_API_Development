# 🚕 Taxi Trip API – Week 6 Homework

This project is a **FastAPI-based RESTful API** developed for the Week 6 homework assignment.  
The API allows authenticated users to insert taxi trip records **one at a time** into a PostgreSQL database and allows public users to retrieve recent trip records.

---

## 🎯 Objective

The API fulfills the following requirements:

- ✅ Insert taxi trip records **one by one** via API (`POST /trips`)
- ✅ Retrieve up to **10 latest trips** (`GET /trips`)
- ✅ User authentication with **JWT**
- ✅ Secure `POST /trips` endpoint (authentication required)
- ✅ Public access to `GET /trips`
- ✅ PostgreSQL as database
- ✅ FastAPI framework

---

## 🗂 Project Structure

week6_homework_fastapi/
├── routers/
│ ├── auth.py # Authentication routes (register, login)
│ └── trips.py # Taxi trip routes
├── database.py # Database connection & session
├── models.py # SQLModel models
├── security.py # Password hashing & JWT helpers
├── main.py # FastAPI app entry point
├── .env # Environment variables
└── README.md

uvicorn main:app --host 0.0.0.0 --port 8001 --reload
Swagger UI:
http://127.0.0.1:8001/docs


Client (curl / Swagger)
        |
        v
   FastAPI App (main.py)
        |
        |-- database.py
        |     └─ PostgreSQL bağlantısı
        |
        |-- models.py
        |     ├─ User
        |     └─ Trip
        |
        |-- security.py
        |     ├─ Password Hash (bcrypt)
        |     └─ JWT Token (create / verify)
        |
        |-- routers/
        |     |
        |     |-- auth.py
        |     |     ├─ POST /register
        |     |     ├─ POST /login
        |     |     └─ get_current_user (JWT doğrulama)
        |     |
        |     |-- trips.py
        |           ├─ POST /trips  (JWT gerekli)
        |           └─ GET /trips   (Public)
        |
        v
   PostgreSQL Database
