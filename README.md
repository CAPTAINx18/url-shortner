# 🔗 URL Shortener

A backend API that shortens long URLs into short codes and redirects to the original URL.

## Sample Output

```
Input:  https://www.google.com
Output: http://localhost:8000/ckRAAq
```

Visiting `http://localhost:8000/ckRAAq` redirects you to Google.

## Tech Stack

- Python
- FastAPI
- Uvicorn

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/your-username/url-shortener.git
   cd url-shortener
   ```

2. Install dependencies
   ```bash
   pip install fastapi uvicorn
   ```

3. Run the server
   ```bash
   uvicorn main:app --reload
   ```

4. Open the interactive API docs
   ```
   http://127.0.0.1:8000/docs
   ```

## Endpoints

- `POST /shorten` — takes a long URL, returns a short code
- `GET /{code}` — redirects to the original URL
