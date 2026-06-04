from fastapi import FastAPI
from fastapi.responses import RedirectResponse
import random
import string

app = FastAPI()

db = {}

def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

@app.post("/shorten")
def shorten_url(url: str):
    code = generate_code()
    db[code] = url
    return {"short_url": f"http://localhost:8000/{code}"}

@app.get("/{code}")
def redirect(code: str):
    if code in db:
        return RedirectResponse(db[code])
    return {"error": "URL not found"}