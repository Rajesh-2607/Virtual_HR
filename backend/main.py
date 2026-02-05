"""
AI Voice Assistant - Virtual HR Interview System
Main FastAPI Application
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from typing import Optional
import os

from .config import settings
from .models import (
    StartInterviewRequest, SubmitAnswerRequest, TextToSpeechRequest,
    DifficultyLevel
)
from .interview_manager import interview_manager
from .speech_service import speech_service


# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="An AI-powered Voice Assistant that simulates real HR interviews"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get the directory containing this file
BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BACKEND_DIR)
FRONTEND_DIR = os.path.join(PROJECT_DIR, "frontend")

# Mount static files
if os.path.exists(FRONTEND_DIR):
    app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


# ==================== Root & Frontend Routes ====================

@app.get("/")
async def serve_frontend():
    """Serve the main frontend application."""
    index_path = os.path.join(FRONTEND_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "Welcome to AI Voice Assistant - Virtual HR Interview System", "version": settings.APP_VERSION}


@app.get("/styles.css")
async def serve_css():
    """Serve the CSS file."""
    css_path = os.path.join(FRONTEND_DIR, "styles.css")
    if os.path.exists(css_path):
        return FileResponse(css_path, media_type="text/css")
    raise HTTPException(status_code=404, detail="CSS file not found")


@app.get("/app.js")
async def serve_js():
    """Serve the JavaScript file."""
    js_path = os.path.join(FRONTEND_DIR, "app.js")
    if os.path.exists(js_path):
        return FileResponse(js_path, media_type="application/javascript")
    raise HTTPException(status_code=404, detail="JavaScript file not found")


# ==================== Interview API Routes ====================

@app.post("/api/interview/start")
async def start_interview(request: StartInterviewRequest):
    """Start a new interview session."""
    try:
        session_id, first_question = interview_manager.start_interview(
            candidate_name=request.candidate_name,
            difficulty=request.difficulty,
            num_questions=request.num_questions
        )
        
        return {
            "success": True,
            "session_id": session_id,
            "message": f"Interview started for {request.candidate_name}",
            "difficulty": request.difficulty.value,
            "total_questions": request.num_questions,
            "current_question": {
                "id": first_question.id,
                "text": first_question.text,
                "category": first_question.category.value,
                "question_number": 1
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/interview/answer")
async def submit_answer(request: SubmitAnswerRequest):
    """Submit an answer to the current question."""
    try:
        evaluation, next_question, is_complete = interview_manager.submit_answer(
            session_id=request.session_id,
            question_id=request.question_id,
            answer_text=request.answer_text,
            response_time=request.response_time_seconds
        )
        
        response = {
            "success": True,
            "evaluation": {
                "score": evaluation.score,
                "feedback": evaluation.feedback,
                "keywords_matched": evaluation.keywords_matched,
                "strengths": evaluation.strengths,
                "improvements": evaluation.improvements
            },
            "is_interview_complete": is_complete
        }
        
        if next_question:
            status = interview_manager.get_session_status(request.session_id)
            response["next_question"] = {
                "id": next_question.id,
                "text": next_question.text,
                "category": next_question.category.value,
                "question_number": status["questions_answered"] + 1
            }
        
        return response
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/interview/{session_id}/status")
async def get_interview_status(session_id: str):
    """Get the current status of an interview session."""
    status = interview_manager.get_session_status(session_id)
    if "error" in status:
        raise HTTPException(status_code=404, detail=status["error"])
    return status


@app.get("/api/interview/{session_id}/current-question")
async def get_current_question(session_id: str):
    """Get the current unanswered question."""
    question = interview_manager.get_current_question(session_id)
    if not question:
        raise HTTPException(status_code=404, detail="No current question or session not found")
    
    return {
        "id": question.id,
        "text": question.text,
        "category": question.category.value
    }


@app.post("/api/interview/{session_id}/complete")
async def complete_interview(session_id: str):
    """Complete the interview and get final results."""
    try:
        result = interview_manager.complete_interview(session_id)
        
        return {
            "success": True,
            "result": {
                "session_id": result.session_id,
                "candidate_name": result.candidate_name,
                "total_questions": result.total_questions,
                "total_score": result.total_score,
                "max_possible_score": result.max_possible_score,
                "percentage_score": result.percentage_score,
                "grade": result.grade,
                "overall_feedback": result.overall_feedback,
                "strengths": result.strengths,
                "areas_for_improvement": result.areas_for_improvement,
                "recommendations": result.recommendations,
                "detailed_evaluations": [
                    {
                        "question_id": e.question_id,
                        "score": e.score,
                        "feedback": e.feedback,
                        "strengths": e.strengths,
                        "improvements": e.improvements
                    }
                    for e in result.detailed_evaluations
                ]
            }
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/interview/{session_id}/result")
async def get_interview_result(session_id: str):
    """Get the result of a completed interview."""
    result = interview_manager.get_result(session_id)
    if not result:
        raise HTTPException(status_code=404, detail="Result not found. Interview may still be in progress.")
    
    return {
        "session_id": result.session_id,
        "candidate_name": result.candidate_name,
        "total_questions": result.total_questions,
        "total_score": result.total_score,
        "max_possible_score": result.max_possible_score,
        "percentage_score": result.percentage_score,
        "grade": result.grade,
        "overall_feedback": result.overall_feedback,
        "strengths": result.strengths,
        "areas_for_improvement": result.areas_for_improvement,
        "recommendations": result.recommendations
    }


# ==================== Speech API Routes ====================

@app.post("/api/speech/prepare")
async def prepare_speech(request: TextToSpeechRequest):
    """Prepare text for browser text-to-speech."""
    speech_data = speech_service.prepare_text_for_speech(request.text)
    return speech_data


@app.get("/api/speech/config")
async def get_speech_config():
    """Get speech configuration."""
    return speech_service.get_speech_config()


# ==================== Utility Routes ====================

@app.get("/api/difficulty-levels")
async def get_difficulty_levels():
    """Get available difficulty levels with descriptions."""
    return {
        "levels": [
            {
                "value": "beginner",
                "label": "🟢 Beginner",
                "description": "Basic HR and technical questions. Ideal for freshers and entry-level candidates."
            },
            {
                "value": "intermediate",
                "label": "🟡 Intermediate",
                "description": "Conceptual and situational questions. For candidates with 2-5 years experience."
            },
            {
                "value": "advanced",
                "label": "🔴 Advanced",
                "description": "In-depth technical and problem-solving questions. For senior professionals."
            }
        ]
    }


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


@app.get("/api/sessions")
async def get_all_sessions():
    """Get all interview sessions (for admin/debug)."""
    return interview_manager.get_all_sessions()
