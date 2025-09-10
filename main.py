from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI(
    title="Organization API",
    description="Backend API for organization management",
    version="1.0.0"
)

class HealthResponse(BaseModel):
    status: str
    version: str

class UserCreate(BaseModel):
    username: str
    email: str
    full_name: str

@app.get("/")
async def root():
    return {"message": "Welcome to Organization API"}

@app.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(status="healthy", version="1.0.0")

@app.get("/api/v1/users")
async def get_users():
    # Mock data for demonstration
    return [
        {"id": 1, "username": "john_doe", "email": "john@example.com"},
        {"id": 2, "username": "jane_smith", "email": "jane@example.com"}
    ]

@app.post("/api/v1/users")
async def create_user(user: UserCreate):
    # Mock user creation
    return {"id": 3, "message": "User created successfully", **user.dict()}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
