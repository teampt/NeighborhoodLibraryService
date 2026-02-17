# Complete Setup Guide

## 1. Install PostgreSQL
Download from: https://www.postgresql.org/download/windows/
Create database: CREATE DATABASE library_db;

## 2. Extract ZIP and open in PyCharm
Open the 'backend' folder

## 3. Create virtual environment
python -m venv venv
venv\Scripts\activate

## 4. Install dependencies
pip install -r requirements.txt

## 5. Configure .env file
Copy .env.example to .env
Edit DATABASE_URL with your password

## 6. Run server
uvicorn app.main:app --reload

## 7. Test
Visit: http://localhost:8000/docs
