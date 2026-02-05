"""
Interview session manager for handling interview flow.
"""
import uuid
from datetime import datetime
from typing import Dict, Optional, List
from .models import (
    InterviewSession, Question, CandidateResponse, ResponseEvaluation,
    InterviewResult, DifficultyLevel
)
from .questions_bank import question_bank
from .evaluation_engine import evaluation_engine


class InterviewManager:
    """Manages interview sessions and flow."""
    
    def __init__(self):
        self.active_sessions: Dict[str, InterviewSession] = {}
        self.completed_sessions: Dict[str, InterviewResult] = {}
    
    def start_interview(
        self, candidate_name: str, difficulty: DifficultyLevel, num_questions: int
    ) -> tuple[str, Question]:
        """Start a new interview session and return the first question."""
        session_id = str(uuid.uuid4())[:8]
        
        # Get questions for this session
        questions = question_bank.get_mixed_questions(difficulty, num_questions)
        
        if not questions:
            raise ValueError(f"No questions available for difficulty: {difficulty}")
        
        # Create session
        session = InterviewSession(
            session_id=session_id,
            candidate_name=candidate_name,
            difficulty=difficulty,
            start_time=datetime.now(),
            questions_asked=[questions[0]],
            responses=[],
            evaluations=[],
            is_completed=False
        )
        
        # Store remaining questions in session metadata
        session._remaining_questions = questions[1:]
        
        self.active_sessions[session_id] = session
        
        return session_id, questions[0]
    
    def submit_answer(
        self, session_id: str, question_id: str, 
        answer_text: str, response_time: float = 0.0
    ) -> tuple[ResponseEvaluation, Optional[Question], bool]:
        """
        Submit an answer and get evaluation.
        Returns (evaluation, next_question, is_interview_complete)
        """
        session = self.active_sessions.get(session_id)
        if not session:
            raise ValueError(f"Session not found: {session_id}")
        
        if session.is_completed:
            raise ValueError("Interview is already completed")
        
        # Find the question
        question = None
        for q in session.questions_asked:
            if q.id == question_id:
                question = q
                break
        
        if not question:
            raise ValueError(f"Question not found: {question_id}")
        
        # Create response record
        response = CandidateResponse(
            question_id=question_id,
            response_text=answer_text,
            response_time_seconds=response_time
        )
        session.responses.append(response)
        
        # Evaluate response
        evaluation = evaluation_engine.evaluate_response(question, response)
        session.evaluations.append(evaluation)
        
        # Get next question if available
        remaining = getattr(session, '_remaining_questions', [])
        
        if remaining:
            # Adaptive question selection based on performance
            next_question = self._select_next_question(session, remaining, evaluation)
            session.questions_asked.append(next_question)
            remaining.remove(next_question)
            session._remaining_questions = remaining
            return evaluation, next_question, False
        else:
            # Interview complete
            session.is_completed = True
            session.end_time = datetime.now()
            return evaluation, None, True
    
    def _select_next_question(
        self, session: InterviewSession, remaining: List[Question], 
        last_evaluation: ResponseEvaluation
    ) -> Question:
        """Select the next question based on adaptive logic."""
        if not remaining:
            return None
        
        # Simple adaptive logic: if candidate did poorly, maybe ask easier question
        # if did well, ask from different category
        
        # For now, use simple round-robin through remaining questions
        # Can be enhanced with more sophisticated adaptive algorithms
        
        avg_score = sum(e.score for e in session.evaluations) / len(session.evaluations)
        
        # If performing well, try to ask from different categories
        if avg_score >= 7:
            asked_categories = {q.category for q in session.questions_asked}
            for q in remaining:
                if q.category not in asked_categories:
                    return q
        
        return remaining[0]
    
    def get_session_status(self, session_id: str) -> dict:
        """Get current status of an interview session."""
        session = self.active_sessions.get(session_id)
        if not session:
            return {"error": "Session not found"}
        
        return {
            "session_id": session_id,
            "candidate_name": session.candidate_name,
            "difficulty": session.difficulty.value,
            "questions_answered": len(session.responses),
            "total_questions": len(session.questions_asked) + len(getattr(session, '_remaining_questions', [])),
            "is_completed": session.is_completed,
            "current_score": sum(e.score for e in session.evaluations),
            "max_possible_current": sum(q.max_score for q in session.questions_asked[:len(session.evaluations)])
        }
    
    def get_current_question(self, session_id: str) -> Optional[Question]:
        """Get the current unanswered question."""
        session = self.active_sessions.get(session_id)
        if not session or session.is_completed:
            return None
        
        # Current question is the last one asked
        if len(session.questions_asked) > len(session.responses):
            return session.questions_asked[-1]
        return None
    
    def complete_interview(self, session_id: str) -> InterviewResult:
        """Complete the interview and generate final results."""
        session = self.active_sessions.get(session_id)
        if not session:
            raise ValueError(f"Session not found: {session_id}")
        
        session.is_completed = True
        session.end_time = datetime.now()
        
        # Generate final result
        result = evaluation_engine.generate_final_result(
            session_id=session_id,
            candidate_name=session.candidate_name,
            questions=[session.questions_asked[i] for i in range(len(session.responses))],
            responses=session.responses,
            evaluations=session.evaluations,
            difficulty=session.difficulty
        )
        
        # Store completed result
        self.completed_sessions[session_id] = result
        
        # Clean up active session
        del self.active_sessions[session_id]
        
        return result
    
    def get_result(self, session_id: str) -> Optional[InterviewResult]:
        """Get the final result of a completed interview."""
        return self.completed_sessions.get(session_id)
    
    def get_all_sessions(self) -> dict:
        """Get summary of all sessions."""
        return {
            "active": list(self.active_sessions.keys()),
            "completed": list(self.completed_sessions.keys())
        }


# Global interview manager instance
interview_manager = InterviewManager()
