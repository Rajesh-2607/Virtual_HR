"""
Evaluation engine for analyzing and scoring candidate responses.
"""
from typing import List, Dict, Tuple
import re
from .models import (
    Question, CandidateResponse, ResponseEvaluation, 
    InterviewResult, DifficultyLevel
)


class EvaluationEngine:
    """Engine for evaluating interview responses."""
    
    def __init__(self):
        # Weights for different evaluation criteria
        self.weights = {
            "keyword_match": 0.3,
            "response_length": 0.2,
            "structure": 0.25,
            "clarity": 0.25
        }
        
        # Positive indicators in responses
        self.positive_indicators = [
            "because", "for example", "specifically", "as a result",
            "i learned", "the outcome", "successfully", "achieved",
            "improved", "developed", "created", "led", "managed",
            "collaborated", "implemented", "designed", "analyzed"
        ]
        
        # Words indicating structured responses (STAR method)
        self.structure_indicators = [
            "situation", "task", "action", "result",
            "first", "then", "finally", "additionally",
            "the challenge was", "my role was", "i decided to",
            "as a result", "the outcome was", "this led to"
        ]
    
    def evaluate_response(self, question: Question, response: CandidateResponse) -> ResponseEvaluation:
        """Evaluate a single response against the question."""
        response_text = response.response_text.lower()
        
        # Calculate individual scores
        keyword_score = self._calculate_keyword_score(question, response_text)
        length_score = self._calculate_length_score(response_text)
        structure_score = self._calculate_structure_score(response_text)
        clarity_score = self._calculate_clarity_score(response_text)
        
        # Calculate weighted total
        total_score = (
            keyword_score * self.weights["keyword_match"] +
            length_score * self.weights["response_length"] +
            structure_score * self.weights["structure"] +
            clarity_score * self.weights["clarity"]
        )
        
        # Scale to question's max score
        final_score = round(total_score * question.max_score / 10, 1)
        
        # Get matched keywords
        matched_keywords = self._get_matched_keywords(question, response_text)
        
        # Generate feedback
        feedback, strengths, improvements = self._generate_feedback(
            question, response_text, keyword_score, length_score, 
            structure_score, clarity_score, matched_keywords
        )
        
        return ResponseEvaluation(
            question_id=question.id,
            score=final_score,
            feedback=feedback,
            keywords_matched=matched_keywords,
            strengths=strengths,
            improvements=improvements
        )
    
    def _calculate_keyword_score(self, question: Question, response_text: str) -> float:
        """Calculate score based on keyword matching."""
        if not question.expected_keywords:
            return 7.0  # Default score if no keywords defined
        
        matched = sum(1 for kw in question.expected_keywords if kw.lower() in response_text)
        ratio = matched / len(question.expected_keywords)
        
        # Also check for positive indicators
        indicator_bonus = sum(0.3 for ind in self.positive_indicators if ind in response_text)
        indicator_bonus = min(indicator_bonus, 2.0)  # Cap bonus
        
        return min(10.0, ratio * 8 + indicator_bonus)
    
    def _get_matched_keywords(self, question: Question, response_text: str) -> List[str]:
        """Get list of keywords that were matched."""
        return [kw for kw in question.expected_keywords if kw.lower() in response_text]
    
    def _calculate_length_score(self, response_text: str) -> float:
        """Calculate score based on response length."""
        word_count = len(response_text.split())
        
        if word_count < 20:
            return 3.0  # Too short
        elif word_count < 50:
            return 5.0  # Brief
        elif word_count < 100:
            return 7.0  # Adequate
        elif word_count < 200:
            return 9.0  # Good detail
        elif word_count < 350:
            return 10.0  # Excellent detail
        else:
            return 8.0  # Potentially too verbose
    
    def _calculate_structure_score(self, response_text: str) -> float:
        """Calculate score based on response structure."""
        score = 5.0  # Base score
        
        # Check for structured response indicators
        for indicator in self.structure_indicators:
            if indicator in response_text:
                score += 0.5
        
        # Check for sentence structure
        sentences = response_text.split('.')
        if len(sentences) >= 3:
            score += 1.0
        
        # Check for paragraphing (indicated by multiple thoughts)
        if any(connector in response_text for connector in ["additionally", "furthermore", "moreover", "also"]):
            score += 0.5
        
        return min(10.0, score)
    
    def _calculate_clarity_score(self, response_text: str) -> float:
        """Calculate score based on clarity and coherence."""
        score = 6.0  # Base score
        
        # Positive: specific examples
        if "for example" in response_text or "for instance" in response_text:
            score += 1.5
        
        # Positive: quantifiable results
        if re.search(r'\d+%|\d+ percent|\d+ people|\d+ team', response_text):
            score += 1.0
        
        # Positive: clear cause-effect
        if "because" in response_text or "as a result" in response_text:
            score += 1.0
        
        # Negative: filler words
        filler_count = sum(1 for filler in ["um", "uh", "like", "you know", "basically"] 
                         if filler in response_text)
        score -= filler_count * 0.3
        
        return max(1.0, min(10.0, score))
    
    def _generate_feedback(
        self, question: Question, response_text: str,
        keyword_score: float, length_score: float,
        structure_score: float, clarity_score: float,
        matched_keywords: List[str]
    ) -> Tuple[str, List[str], List[str]]:
        """Generate detailed feedback for the response."""
        strengths = []
        improvements = []
        feedback_parts = []
        
        # Analyze keyword matching
        if keyword_score >= 7:
            strengths.append("Good use of relevant terminology and concepts")
        elif keyword_score < 5:
            improvements.append("Try to include more relevant keywords and concepts in your response")
        
        # Analyze length
        word_count = len(response_text.split())
        if length_score >= 8:
            strengths.append("Response provided good level of detail")
        elif length_score <= 5:
            improvements.append("Consider providing more detailed responses with specific examples")
        elif length_score == 8.0 and word_count > 350:
            improvements.append("Response was comprehensive but could be more concise")
        
        # Analyze structure
        if structure_score >= 7:
            strengths.append("Well-structured response with clear organization")
        elif structure_score < 5:
            improvements.append("Use the STAR method (Situation, Task, Action, Result) to structure your responses")
        
        # Analyze clarity
        if clarity_score >= 7:
            strengths.append("Clear and coherent communication")
        elif clarity_score < 5:
            improvements.append("Focus on being more specific and providing concrete examples")
        
        # Check for specific positive elements
        if "for example" in response_text or "for instance" in response_text:
            strengths.append("Effective use of examples to illustrate points")
        
        if re.search(r'\d+%|\d+ percent', response_text):
            strengths.append("Good use of quantifiable metrics")
        
        if any(ind in response_text for ind in ["i learned", "this taught me", "takeaway"]):
            strengths.append("Shows self-reflection and learning")
        
        # Generate overall feedback
        avg_score = (keyword_score + length_score + structure_score + clarity_score) / 4
        
        if avg_score >= 8:
            feedback_parts.append("Excellent response!")
        elif avg_score >= 6:
            feedback_parts.append("Good response with room for improvement.")
        elif avg_score >= 4:
            feedback_parts.append("Adequate response but could be strengthened.")
        else:
            feedback_parts.append("This response needs significant improvement.")
        
        if matched_keywords:
            feedback_parts.append(f"You effectively addressed: {', '.join(matched_keywords[:3])}.")
        
        if improvements:
            feedback_parts.append(f"Consider: {improvements[0]}")
        
        return " ".join(feedback_parts), strengths, improvements
    
    def generate_final_result(
        self, session_id: str, candidate_name: str,
        questions: List[Question], responses: List[CandidateResponse],
        evaluations: List[ResponseEvaluation], difficulty: DifficultyLevel
    ) -> InterviewResult:
        """Generate the final interview result with comprehensive feedback."""
        
        total_score = sum(e.score for e in evaluations)
        max_score = sum(q.max_score for q in questions)
        percentage = round((total_score / max_score) * 100, 1) if max_score > 0 else 0
        
        # Determine grade
        grade = self._calculate_grade(percentage)
        
        # Aggregate strengths and improvements
        all_strengths = []
        all_improvements = []
        for e in evaluations:
            all_strengths.extend(e.strengths)
            all_improvements.extend(e.improvements)
        
        # Remove duplicates while preserving order
        unique_strengths = list(dict.fromkeys(all_strengths))[:5]
        unique_improvements = list(dict.fromkeys(all_improvements))[:5]
        
        # Generate overall feedback
        overall_feedback = self._generate_overall_feedback(
            percentage, grade, difficulty, unique_strengths, unique_improvements
        )
        
        # Generate recommendations
        recommendations = self._generate_recommendations(
            percentage, difficulty, unique_improvements
        )
        
        return InterviewResult(
            session_id=session_id,
            candidate_name=candidate_name,
            total_questions=len(questions),
            total_score=total_score,
            max_possible_score=max_score,
            percentage_score=percentage,
            grade=grade,
            overall_feedback=overall_feedback,
            strengths=unique_strengths,
            areas_for_improvement=unique_improvements,
            detailed_evaluations=evaluations,
            recommendations=recommendations
        )
    
    def _calculate_grade(self, percentage: float) -> str:
        """Calculate letter grade from percentage."""
        if percentage >= 90:
            return "A+ (Outstanding)"
        elif percentage >= 85:
            return "A (Excellent)"
        elif percentage >= 80:
            return "A- (Very Good)"
        elif percentage >= 75:
            return "B+ (Good)"
        elif percentage >= 70:
            return "B (Above Average)"
        elif percentage >= 65:
            return "B- (Satisfactory)"
        elif percentage >= 60:
            return "C+ (Acceptable)"
        elif percentage >= 55:
            return "C (Needs Improvement)"
        elif percentage >= 50:
            return "C- (Below Average)"
        else:
            return "D (Unsatisfactory)"
    
    def _generate_overall_feedback(
        self, percentage: float, grade: str, difficulty: DifficultyLevel,
        strengths: List[str], improvements: List[str]
    ) -> str:
        """Generate comprehensive overall feedback."""
        difficulty_text = {
            DifficultyLevel.BEGINNER: "beginner",
            DifficultyLevel.INTERMEDIATE: "intermediate",
            DifficultyLevel.ADVANCED: "advanced"
        }
        
        feedback_parts = []
        
        if percentage >= 85:
            feedback_parts.append(
                f"Congratulations! You performed exceptionally well in this {difficulty_text[difficulty]}-level interview. "
                "Your responses demonstrated strong communication skills and relevant experience."
            )
        elif percentage >= 70:
            feedback_parts.append(
                f"Good performance in this {difficulty_text[difficulty]}-level interview. "
                "You showed competence across most areas with some room for improvement."
            )
        elif percentage >= 55:
            feedback_parts.append(
                f"Acceptable performance in this {difficulty_text[difficulty]}-level interview. "
                "There are several areas where you could strengthen your responses."
            )
        else:
            feedback_parts.append(
                f"This {difficulty_text[difficulty]}-level interview highlighted areas that need significant development. "
                "With practice and preparation, you can improve your performance."
            )
        
        if strengths:
            feedback_parts.append(f"Key strengths include: {strengths[0].lower()}.")
        
        if improvements:
            feedback_parts.append(f"Primary area for growth: {improvements[0].lower()}.")
        
        return " ".join(feedback_parts)
    
    def _generate_recommendations(
        self, percentage: float, difficulty: DifficultyLevel,
        improvements: List[str]
    ) -> List[str]:
        """Generate actionable recommendations."""
        recommendations = []
        
        # General recommendations based on score
        if percentage < 60:
            recommendations.append("Practice answering common interview questions using the STAR method")
            recommendations.append("Prepare 5-7 specific examples from your experience that showcase different skills")
        
        if percentage < 75:
            recommendations.append("Focus on providing more specific, quantifiable examples in your responses")
            recommendations.append("Record yourself answering questions to improve clarity and confidence")
        
        if percentage < 85:
            recommendations.append("Research the company thoroughly before interviews to provide tailored responses")
        
        # Recommendations based on improvements needed
        if any("keyword" in imp.lower() for imp in improvements):
            recommendations.append("Review job descriptions and incorporate relevant terminology in your answers")
        
        if any("detail" in imp.lower() or "example" in imp.lower() for imp in improvements):
            recommendations.append("Prepare detailed stories that demonstrate your skills with specific outcomes")
        
        if any("structure" in imp.lower() or "star" in imp.lower() for imp in improvements):
            recommendations.append("Learn and practice the STAR method for behavioral questions")
        
        # Difficulty-specific recommendations
        if difficulty == DifficultyLevel.ADVANCED:
            recommendations.append("For advanced interviews, prepare examples that demonstrate leadership and strategic thinking")
        
        # Ensure we have at least some recommendations
        if not recommendations:
            recommendations.append("Continue practicing to maintain and improve your interview skills")
            recommendations.append("Seek feedback from mentors or peers on your interview responses")
        
        return recommendations[:5]  # Return top 5 recommendations


# Global evaluation engine instance
evaluation_engine = EvaluationEngine()
