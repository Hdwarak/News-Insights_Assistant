from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from assistant import ArticleAssistant

app = FastAPI(title="News AI Assistant Service", version="1.0.0")

# Initialize assistant
try:
    assistant = ArticleAssistant()
    print("✓ AI Assistant initialized successfully")
except Exception as e:
    print(f"✗ Failed to initialize AI Assistant: {e}")
    assistant = None


class QuestionRequest(BaseModel):
    article_title: str
    article_content: str
    question: str


class QuestionResponse(BaseModel):
    answer: str


@app.get("/")
async def root():
    return {
        "service": "News AI Assistant",
        "status": "running" if assistant else "error",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    if assistant is None:
        raise HTTPException(status_code=503, detail="AI Assistant not initialized")
    return {"status": "healthy"}


@app.post("/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    """Answer a question about an article"""
    if assistant is None:
        raise HTTPException(
            status_code=503, 
            detail="AI Assistant not initialized. Check API keys."
        )
    
    try:
        answer = await assistant.ask(
            article_title=request.article_title,
            article_content=request.article_content,
            question=request.question
        )
        return QuestionResponse(answer=answer)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
