Email Automation (FastAPI)

This project is a FastAPI-based backend application that handles customer orders and sends an automated order confirmation email using SendGrid. It demonstrates backend API development, third-party email integration, and secure handling of API keys through environment variables.

=> Features

REST API built with FastAPI

Order validation and price calculation

Automated email confirmation

Secure API key usage (no secrets in code)

=> Technologies

Python

FastAPI

Pydantic

SendGrid

▶️ How to Run

Install dependencies:
pip install fastapi uvicorn sendgrid


Set environment variables for SENDGRID_API_KEY and SENDER_EMAIL

Start the server:
uvicorn main:app --reload