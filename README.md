# 🔗 FastAPI URL Shortener

A simple **URL Shortener** built with [FastAPI](https://fastapi.tiangolo.com/).  
It supports **custom shortcodes**, **expiry times**, **redirection**, and **CORS-enabled APIs**.  
All requests and responses are logged using a **custom middleware**.

---

## 🚀 Features
- Shorten long URLs with unique shortcodes
- Support for **custom codes** (alphanumeric, 4–10 chars)
- Default validity of **30 minutes** if not provided
- Redirects short link → long URL
- Expired links return proper error
- Logging of every request and response
- CORS enabled for frontend integration
- In-memory storage (no database)

---

## 📂 Project Structure
url_shortener/
│── main.py # FastAPI entry point (API routes)
│── models.py # Pydantic models (request/response)
│── middleware.py # Custom logging middleware
│── utils.py # Shortcode generation, expiry validation
│── requirements.txt # Project dependencies
│── README.md # Project documentation
