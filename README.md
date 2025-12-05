# 📂 MyArchive - Digital File Management System

A simple, Django-based web application to upload, organize, and view digital files. It features automatic categorization, a split-screen viewer, and instant search functionality.

## 🚀 Features

* **Dashboard:** View the latest 5 uploads and files categorized by type (Images, PDFs, Videos).
* **File Viewer:** Dedicated detail page with split-screen view (Embedded PDF viewer, Video player, and Image preview).
* **Organization:** Create folders (Collections) or upload loose files.
* **Instant Search:** Live search functionality powered by **HTMX** to filter files and folders instantly.
* **Management:** Upload multiple files at once and delete files securely.
* **OCR Integration:** (Optional) Extracts text from images/PDFs using Tesseract for content searching.

## 🛠️ Tech Stack

* **Backend:** Django 5.0.6, Python 3.12
* **Frontend:** HTML5, Tailwind CSS (via CDN), HTMX
* **Database:** SQLite (Default Django DB)
* **Utilities:** Pillow (Image processing), Pytesseract (OCR), Django-HTMX

## 📦 Prerequisites

1.  **Python 3.x** installed.
2.  **Tesseract-OCR** installed on your system (if using the text extraction feature).
    * *Windows:* [Download Installer](https://github.com/UB-Mannheim/tesseract/wiki) and add path to your environment variables.
    * *Linux:* `sudo apt-get install tesseract-ocr`

## ⚙️ Installation & Setup

1.  **Clone the repository** (or download source code):
    ```bash
    git clone [https://github.com/yourusername/myarchive.git](https://github.com/yourusername/myarchive.git)
    cd myarchive
    ```

2.  **Create a Virtual Environment:**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply Database Migrations:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

5.  **Run the Server:**
    ```bash
    python manage.py runserver
    ```

6.  **Access the App:**
    Open your browser and go to: `http://127.0.0.1:8000/`

## 📄 Requirements.txt

```text
Django==5.0.6
Pillow
django-htmx
pytesseract