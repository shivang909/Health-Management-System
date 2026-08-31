# Health Management System

A Python desktop Health Management System built with Tkinter/customtkinter and MySQL.

## Important security note

This repository is intended to contain source code and database structure only. **Do not commit real patient records, passwords, Gmail app passwords, API keys, or other secrets.**

## Requirements

- Python 3.10+
- MySQL Server
- MySQL database named `health_management_system`

Install Python packages:

```text
pip install -r requirements.txt
```

## Database setup

1. Open MySQL Workbench (or another MySQL GUI).
2. Open `database_schema.sql`.
3. Execute the script to create the database and tables.
4. Create your own local admin/doctor/patient test data. Do not use real personal data in a public demo.

## Local configuration

1. Copy `.env.example` to `.env`.
2. Fill in your local MySQL credentials.
3. If OTP/email features are required, add a Gmail address and a Gmail **App Password**.
4. Never commit `.env`. The `.gitignore` file already excludes it.

Example:

```text
DB_HOST=127.0.0.1
DB_USER=root
DB_PASSWORD=your_local_mysql_password
DB_NAME=health_management_system
EMAIL_ADDRESS=your_email@example.com
EMAIL_PASSWORD=your_gmail_app_password
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
```

## Running

The main application entry points are `health_management_system.py` and `main_wbuttons.py`. Run the one you normally use from your IDE.

## Public repository checklist

- [x] Secrets moved to environment variables
- [x] `.env` ignored
- [x] Python cache removed
- [x] IDE files removed
- [x] Generated patient QR/PDF files removed
- [x] SQL structure provided without real records
- [x] Dependencies listed in `requirements.txt`
