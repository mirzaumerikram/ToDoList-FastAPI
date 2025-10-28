# 📝 FastAPI To-Do List API

A simple and lightweight **To-Do List REST API** built with **FastAPI** and **SQLAlchemy**, connected to a **Neon PostgreSQL database**.  
Deployed seamlessly on **Vercel** for fast and scalable performance.

---

## 🚀 Features

- ⚡ **FastAPI** for blazing-fast backend performance  
- 🗄️ **Neon PostgreSQL** as a cloud-hosted database  
- 🧱 **SQLAlchemy ORM** for clean database interaction  
- 🌐 **Vercel Deployment** for serverless scalability  
- 🧰 Minimal, beginner-friendly code with only three endpoints  

---

## 🧩 API Endpoints

### `GET /todos`
Fetch all todos.

**Response Example**
```json
[
  { "id": 1, "task": "Learn FastAPI" },
  { "id": 2, "task": "Deploy on Vercel" }
]
