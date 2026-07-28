from datetime import datetime, timedelta, timezone

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from pydantic import BaseModel

import jwt

from .rag_chain import ask
from .users import USERS


SECRET_KEY = "my secret key"
ALGORITHM = "HS256"
TOKEN_EXPIRY_HOURS = 8


app = FastAPI(
    title="RBAC RAG"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["POST"],
    allow_headers=["*"],
)

security = HTTPBearer()


class LoginRequest(BaseModel):
    username: str
    password: str


class ChatRequest(BaseModel):
    question: str


def create_token(username: str, role: str) -> str:

    payload = {
        "username": username,
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(hours=TOKEN_EXPIRY_HOURS),
    }

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):

    token = credentials.credentials

    try:

        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

    except jwt.ExpiredSignatureError:

        raise HTTPException(status_code=401, detail="Session expired. Please log in again.")

    except jwt.InvalidTokenError:

        raise HTTPException(status_code=401, detail="Invalid session.")

    return payload


@app.post("/chat")
def chat(request: ChatRequest, current_user: dict = Depends(get_current_user)):

    result = ask(
        question=request.question,
        role=current_user["role"],  
    )

    return result


@app.post("/login")
def login(request: LoginRequest):

    for user in USERS:

        if (

            user.username == request.username

            and

            user.password == request.password  

        ):

            token = create_token(user.username, user.role)

            return {

                "success": True,

                "username": user.username,

                "role": user.role,

                "token": token,

            }

    raise HTTPException(status_code=401, detail="Invalid username or password.")