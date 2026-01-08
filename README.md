## 🚀 Project Overview

This project is a **blog platform built with Django**, implementing a real-world use case of content creation, authentication, and dynamic rendering of posts. It highlights clean architecture and Django best practices — ideal to demonstrate to recruiters and interviewers. ([GitHub][1])

---

## 🧠 Key Features

✅ User Registration & Login
✅ Create, Read, Update & Delete Blog Posts
✅ Media Uploads (Images)
✅ User-specific Content Management
✅ Beautiful UI with HTML & CSS
✅ Template based rendering
✅ MVC (MVT) Application Structure

> 💼 Shows understanding of Django’s **Models, Views, Templates, Routing, Authentication and Static/Media handling**.

---

## 🛠️ Tech Stack

| Component    | Technology         |
| ------------ | ------------------ |
| Backend      | Python & Django    |
| Database     | SQLite (built-in)  |
| Frontend     | HTML, CSS          |
| Deployment   | Local Development  |
| Architecture | MVC / MVT (Django) |

---

## 📦 Project Structure

```
final-django-blog/
├── blog02/              # Main Django project configuration
├── posts/               # Blog app (models, views, urls)
├── users/               # User authentication & profiles
├── templates/           # HTML templates
├── static/              # CSS and static files
├── media/               # Uploaded images
├── db.sqlite3           # Database
├── manage.py            # Django manager CLI
```

---

## 🔧 Prerequisites

Before running locally, make sure **Python 3.8+** and **pip** are installed.

---

## 🏁 Getting Started — Run Locally

1. **Clone the repository**

   ```bash
   git clone https://github.com/thenitinjaiswal/final-django-blog.git
   cd final-django-blog
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python3 -m venv venv
   source venv/bin/activate    # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Start the development server**

   ```bash
   python manage.py runserver
   ```

6. **Open in browser**
   Visit: `http://127.0.0.1:8000/`

---

## 🧪 What You Learn From This Project

This project is excellent for demonstrating:

✨ Django Project Setup & Configuration
✨ Models, Views, Templates & Routing
✨ Authentication & Authorization
✨ Template Inheritance & Context Rendering
✨ Handling Media & Static Files
✨ CRUD Operations via Django ORM

[1]: https://github.com/thenitinjaiswal/final-django-blog "GitHub - thenitinjaiswal/final-django-blog"
