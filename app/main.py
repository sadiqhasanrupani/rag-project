from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI

from app.auth.dependencies import get_current_user
from app.auth.router import router as auth_router
from app.auth.schemas import UserOut

# Importing app.core.config triggers Settings() at import time, so a missing
# JWT_SECRET fails the container at startup rather than on the first request.


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # Nothing to warm up yet — the RAG index/model load lands on Day 2.
    yield


app = FastAPI(title="FinSolve", lifespan=lifespan)
app.include_router(auth_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


# Protected placeholder — real retrieval-backed chat lands Day 2. Kept here,
# rather than in app/chat/, so JWT auth end-to-end is demoable today.
# TODO (Day 2): move this into app/chat/router.py once retrieval exists.
@app.post("/chat")
def chat(message: str = "Hello", current_user: UserOut = Depends(get_current_user)) -> dict[str, str]:
    return {
        "message": f"Hello {current_user.username}! Chat is not implemented yet.",
        "role": current_user.role.value,
    }
