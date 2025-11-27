# 📌 TODO Application (Django)

A simple Django-based TODO application built as part of the **AI-Assisted Development** homework.
The project was developed with the help of AI tools such as ChatGPT, Copilot, or Cursor.

---

## 🚀 Features

This application allows you to:

* Create TODO items
* Edit TODO items
* Delete TODO items
* Assign due dates
* Mark tasks as completed / not completed
* View the full list of tasks
* Manage tasks through Django Admin
* Run automated tests for core functionality

---

## 📦 Technologies Used

* Python 3.x
* Django 5.x
* Bootstrap 5 (via CDN)
* SQLite (default database)

---

## 📁 Project Structure

```
todo_project/
├─ todo_project/
│  ├─ settings.py
│  ├─ urls.py
│  ├─ ...
├─ todos/
│  ├─ models.py
│  ├─ views.py
│  ├─ urls.py
│  ├─ forms.py
│  ├─ tests.py
│  ├─ admin.py
│  └─ ...
├─ templates/
│  ├─ base.html
│  ├─ home.html
│  ├─ todo_form.html
│  └─ todo_confirm_delete.html
├─ manage.py
└─ README.md
```

---

## 🛠 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>/01-todo
```

### 2. Install dependencies

Using pip:

```bash
pip install django
```

Or using uv:

```bash
uv pip install django
```

### 3. Apply database migrations

```bash
python manage.py migrate
```

### 4. (Optional) Create a superuser

```bash
python manage.py createsuperuser
```

### 5. Run the development server

```bash
python manage.py runserver
```

Application will be available at:

```
http://127.0.0.1:8000/
```

Django Admin:

```
http://127.0.0.1:8000/admin/
```

---

## 🧪 Running Tests

The project includes basic tests for CRUD operations and view logic.

Run tests with:

```bash
python manage.py test
```

---

## 📄 Key Project Files

### Models (`todos/models.py`)

Defines the `Todo` model with:

* `title` — task title
* `description` — task description
* `due_date` — deadline
* `resolved` — completion status
* `created_at`, `updated_at` — timestamps

### Views (`todos/views.py`)

Implements:

* Task list view
* Task creation
* Task update
* Task deletion
* Toggle resolved status

### Templates (`templates/`)

* `base.html` — layout template
* `home.html` — task list
* `todo_form.html` — create/edit form
* `todo_confirm_delete.html` — delete confirmation

---

## 🤖 AI-Assisted Development

This project was created with the help of AI tools, including:

* ChatGPT

AI assisted in:

* Generating models and views
* Building templates
* Writing and fixing tests
* Troubleshooting errors

---

## 📌 License

This is a learning project.
Feel free to use, modify, and extend it however you like.
