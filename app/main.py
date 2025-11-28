from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import AskRequest, AskResponse
from app.services.chat_service import generate_reply
from app.config import OPENAI_MODEL

app = FastAPI(
    title="AI Home Assistant Backend",
    version="0.1.0",
    description="FastAPI backend for a ChatGPT-powered home assistant.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    return {"status": "ok", "model": OPENAI_MODEL}


@app.post("/ask", response_model=AskResponse)
async def ask(request: AskRequest):
    try:
        reply = await generate_reply(request.prompt)
    except Exception as e:
        import traceback
        print("=== OPENAI ERROR START ===")
        traceback.print_exc()
        print("=== OPENAI ERROR END ===")
        raise HTTPException(status_code=500, detail=str(e))  # 👈 show real message

    return AskResponse(reply=reply, model=OPENAI_MODEL)
