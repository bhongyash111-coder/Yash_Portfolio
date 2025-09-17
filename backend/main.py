# backend/main.py
from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()  # <-- IMPORTANT

# Allow your frontend (deployed on Vercel) to call this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later you can restrict to your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# simple in-memory storage (for demo only)
messages = []

@app.post("/contact")
async def contact(
    name: str = Form(...),
    email: str = Form(...),
    message: str = Form(...)
):
    new_message = {"name": name, "email": email, "message": message}
    messages.append(new_message)

    # For testing: print in backend console
    print("📩 New message received:", new_message)

    return {"success": True, "msg": "Message received successfully!"}

@app.get("/messages")
async def get_messages():
    """ See stored messages (for debugging only). """
    return messages
