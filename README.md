# Task Tracker CLI + Gradio UI

A simple Python task tracker application that works in two ways:

1️⃣ Command Line (Terminal)  
2️⃣ Gradio Web Interface (local + public link)

Tasks are stored locally in `tasks.json`, so they remain saved even after closing the app.
The Gradio UI provides a browser-based interface for adding, completing, and deleting tasks, with automatic public link generation.

---

## 📌 Features

- Add new tasks  
- List tasks  
- Mark tasks complete  
- Delete tasks  
- Identify tasks by:
  - ID
  - title
  - description
- Data stored in JSON  
- CLI and Gradio UI share same data  
- Public sharable Gradio link  

---

## 📁 Project Structure

Optional (for browser UI)

Install Gradio:
pip install gradio

How to Run (CLI)
Inside project folder:

python3 main.py

How to Run (Gradio interface basic frontend)

python3 gradio_ui.py
