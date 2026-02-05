"""
Data models for the HR AI Voice Assistant.
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from enum import Enum
from datetime import datetime


class DifficultyLevel(str, Enum):
    """Interview difficulty levels."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class QuestionCategory(str, Enum):
    """Categories of interview questions."""
    BEHAVIORAL = "behavioral"
    TECHNICAL = "technical"
    SITUATIONAL = "situational"
    HR_GENERAL = "hr_general"
    PROBLEM_SOLVING = "problem_solving"


class Question(BaseModel):
    """Model representing an interview question."""
    id: str
    text: str
    category: QuestionCategory
    difficulty: DifficultyLevel
    expected_keywords: List[str] = []
    follow_up_questions: List[str] = []
    max_score: int = 10


class CandidateResponse(BaseModel):
    """Model for candidate's response to a question."""
    question_id: str
    response_text: str
    response_time_seconds: float = 0.0


class ResponseEvaluation(BaseModel):
    """Evaluation of a single response."""
    question_id: str
    score: float = Field(ge=0, le=10)
    feedback: str
    keywords_matched: List[str] = []
    strengths: List[str] = []
    improvements: List[str] = []


class InterviewSession(BaseModel):
    """Model representing an interview session."""
    session_id: str
    candidate_name: str
    difficulty: DifficultyLevel
    start_time: datetime
    end_time: Optional[datetime] = None
    questions_asked: List[Question] = []
    responses: List[CandidateResponse] = []
    evaluations: List[ResponseEvaluation] = []
    is_completed: bool = False


class InterviewResult(BaseModel):
    """Final interview result and feedback."""
    session_id: str
    candidate_name: str
    total_questions: int
    total_score: float
    max_possible_score: float
    percentage_score: float
    grade: str
    overall_feedback: str
    strengths: List[str]
    areas_for_improvement: List[str]
    detailed_evaluations: List[ResponseEvaluation]
    recommendations: List[str]


class StartInterviewRequest(BaseModel):
    """Request model to start an interview."""
    candidate_name: str
    difficulty: DifficultyLevel = DifficultyLevel.INTERMEDIATE
    num_questions: int = Field(default=5, ge=3, le=15)


class SubmitAnswerRequest(BaseModel):
    """Request model to submit an answer."""
    session_id: str
    question_id: str
    answer_text: str
    response_time_seconds: float = 0.0


class TextToSpeechRequest(BaseModel):
    """Request model for text-to-speech."""
    text: str
    rate: Optional[int] = 150


class SpeechToTextResponse(BaseModel):
    """Response model for speech-to-text."""
    text: str
    confidence: float = 1.0
