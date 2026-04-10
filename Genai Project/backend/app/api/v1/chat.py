import asyncio
import json

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.interaction import Interaction
from app.schemas.chat import ChatRequest, ChatResponse
from app.schemas.product import ProductOut
from app.services.chat_service import ChatService
from app.services.recommendation_service import RecommendationService

router = APIRouter(prefix="/chat", tags=["chat"])
chat_service = ChatService()


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)) -> ChatResponse:
    products = RecommendationService.fetch_relevant_products(db, request.message)
    context = "\n".join(
        [f"- {p.title} ({p.brand}) ${p.price}: {p.description}" for p in products]
    )
    answer = chat_service.generate_answer(request.message, context)

    interaction = Interaction(
        session_id=request.session_id,
        user_message=request.message,
        assistant_response=answer,
    )
    db.add(interaction)
    db.commit()

    product_outs = [ProductOut.model_validate(p) for p in products]
    return ChatResponse(answer=answer, products=product_outs)


@router.post("/stream")
def chat_stream(request: ChatRequest, db: Session = Depends(get_db)) -> StreamingResponse:
    products = RecommendationService.fetch_relevant_products(db, request.message)
    context = "\n".join(
        [f"- {p.title} ({p.brand}) ${p.price}: {p.description}" for p in products]
    )
    full_answer = chat_service.generate_answer(request.message, context)

    interaction = Interaction(
        session_id=request.session_id,
        user_message=request.message,
        assistant_response=full_answer,
    )
    db.add(interaction)
    db.commit()

    product_outs = [ProductOut.model_validate(p).model_dump() for p in products]

    async def event_generator():
        if product_outs:
            yield f"data: {json.dumps({'products': product_outs})}\n\n"
        for token in full_answer.split():
            payload = {"token": token + " "}
            yield f"data: {json.dumps(payload)}\n\n"
            await asyncio.sleep(0.015)
        yield 'data: {"done": true}\n\n'

    return StreamingResponse(event_generator(), media_type="text/event-stream")
