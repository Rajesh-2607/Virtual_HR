"""
Question bank for HR interviews with multiple difficulty levels.
"""
from typing import List, Dict
from .models import Question, DifficultyLevel, QuestionCategory


class QuestionBank:
    """Manages the collection of interview questions."""
    
    def __init__(self):
        self.questions = self._initialize_questions()
    
    def _initialize_questions(self) -> List[Question]:
        """Initialize the question bank with predefined questions."""
        questions = []
        
        # ==================== BEGINNER LEVEL ====================
        
        # Beginner - HR General
        questions.extend([
            Question(
                id="bg_hr_001",
                text="Tell me about yourself and your background.",
                category=QuestionCategory.HR_GENERAL,
                difficulty=DifficultyLevel.BEGINNER,
                expected_keywords=["experience", "education", "skills", "background", "career"],
                follow_up_questions=["What motivated you to choose this career path?"]
            ),
            Question(
                id="bg_hr_002",
                text="Why are you interested in this position?",
                category=QuestionCategory.HR_GENERAL,
                difficulty=DifficultyLevel.BEGINNER,
                expected_keywords=["opportunity", "growth", "skills", "interest", "passion", "company"],
                follow_up_questions=["What do you know about our company?"]
            ),
            Question(
                id="bg_hr_003",
                text="What are your greatest strengths?",
                category=QuestionCategory.HR_GENERAL,
                difficulty=DifficultyLevel.BEGINNER,
                expected_keywords=["strength", "skill", "ability", "good at", "excel"],
                follow_up_questions=["Can you give me an example of how you used this strength?"]
            ),
            Question(
                id="bg_hr_004",
                text="Where do you see yourself in five years?",
                category=QuestionCategory.HR_GENERAL,
                difficulty=DifficultyLevel.BEGINNER,
                expected_keywords=["growth", "career", "goal", "future", "develop", "learn"],
                follow_up_questions=["How does this role fit into your long-term plans?"]
            ),
            Question(
                id="bg_hr_005",
                text="Why did you leave your last job, or why are you looking to leave your current job?",
                category=QuestionCategory.HR_GENERAL,
                difficulty=DifficultyLevel.BEGINNER,
                expected_keywords=["opportunity", "growth", "challenge", "new", "career"],
                follow_up_questions=["What did you learn from your previous experience?"]
            ),
        ])
        
        # Beginner - Behavioral
        questions.extend([
            Question(
                id="bg_bh_001",
                text="Describe a time when you had to work as part of a team.",
                category=QuestionCategory.BEHAVIORAL,
                difficulty=DifficultyLevel.BEGINNER,
                expected_keywords=["team", "collaboration", "together", "helped", "contribution", "group"],
                follow_up_questions=["What was your specific role in the team?"]
            ),
            Question(
                id="bg_bh_002",
                text="Tell me about a time when you faced a challenge and how you overcame it.",
                category=QuestionCategory.BEHAVIORAL,
                difficulty=DifficultyLevel.BEGINNER,
                expected_keywords=["challenge", "problem", "solution", "overcome", "resolved", "learned"],
                follow_up_questions=["What would you do differently if faced with the same situation?"]
            ),
            Question(
                id="bg_bh_003",
                text="Describe a situation where you had to meet a tight deadline.",
                category=QuestionCategory.BEHAVIORAL,
                difficulty=DifficultyLevel.BEGINNER,
                expected_keywords=["deadline", "time", "organized", "prioritized", "completed", "managed"],
                follow_up_questions=["How do you typically prioritize your tasks?"]
            ),
        ])
        
        # Beginner - Technical (Basic)
        questions.extend([
            Question(
                id="bg_tc_001",
                text="What technical skills do you have that are relevant to this position?",
                category=QuestionCategory.TECHNICAL,
                difficulty=DifficultyLevel.BEGINNER,
                expected_keywords=["skill", "experience", "knowledge", "proficient", "familiar"],
                follow_up_questions=["How did you acquire these skills?"]
            ),
            Question(
                id="bg_tc_002",
                text="How do you stay updated with the latest trends in your field?",
                category=QuestionCategory.TECHNICAL,
                difficulty=DifficultyLevel.BEGINNER,
                expected_keywords=["learn", "read", "course", "training", "update", "news", "community"],
                follow_up_questions=["Can you share something new you learned recently?"]
            ),
        ])
        
        # ==================== INTERMEDIATE LEVEL ====================
        
        # Intermediate - Situational
        questions.extend([
            Question(
                id="in_st_001",
                text="How would you handle a situation where you disagree with your manager's decision?",
                category=QuestionCategory.SITUATIONAL,
                difficulty=DifficultyLevel.INTERMEDIATE,
                expected_keywords=["communicate", "discuss", "understand", "perspective", "professional", "respect"],
                follow_up_questions=["Have you ever faced such a situation before?"]
            ),
            Question(
                id="in_st_002",
                text="If you noticed a colleague was struggling with their workload, what would you do?",
                category=QuestionCategory.SITUATIONAL,
                difficulty=DifficultyLevel.INTERMEDIATE,
                expected_keywords=["help", "support", "team", "communicate", "assist", "collaborate"],
                follow_up_questions=["How do you balance helping others with your own responsibilities?"]
            ),
            Question(
                id="in_st_003",
                text="How would you prioritize multiple urgent tasks with the same deadline?",
                category=QuestionCategory.SITUATIONAL,
                difficulty=DifficultyLevel.INTERMEDIATE,
                expected_keywords=["priority", "impact", "communicate", "organize", "manage", "delegate"],
                follow_up_questions=["Can you give me an example of when you did this successfully?"]
            ),
        ])
        
        # Intermediate - Behavioral
        questions.extend([
            Question(
                id="in_bh_001",
                text="Tell me about a time when you had to adapt to a significant change at work.",
                category=QuestionCategory.BEHAVIORAL,
                difficulty=DifficultyLevel.INTERMEDIATE,
                expected_keywords=["adapt", "change", "flexible", "learned", "adjusted", "positive"],
                follow_up_questions=["What strategies do you use to cope with change?"]
            ),
            Question(
                id="in_bh_002",
                text="Describe a situation where you had to persuade someone to see things your way.",
                category=QuestionCategory.BEHAVIORAL,
                difficulty=DifficultyLevel.INTERMEDIATE,
                expected_keywords=["persuade", "communicate", "evidence", "listen", "understand", "compromise"],
                follow_up_questions=["What makes you effective at persuading others?"]
            ),
            Question(
                id="in_bh_003",
                text="Tell me about a time when you made a mistake at work. How did you handle it?",
                category=QuestionCategory.BEHAVIORAL,
                difficulty=DifficultyLevel.INTERMEDIATE,
                expected_keywords=["mistake", "responsibility", "learned", "corrected", "improved", "honest"],
                follow_up_questions=["What systems do you have in place to prevent similar mistakes?"]
            ),
            Question(
                id="in_bh_004",
                text="Describe a project you're particularly proud of and your contribution to it.",
                category=QuestionCategory.BEHAVIORAL,
                difficulty=DifficultyLevel.INTERMEDIATE,
                expected_keywords=["project", "contribution", "result", "achievement", "impact", "team"],
                follow_up_questions=["What challenges did you face during this project?"]
            ),
        ])
        
        # Intermediate - Technical
        questions.extend([
            Question(
                id="in_tc_001",
                text="Explain a complex technical concept to someone without a technical background.",
                category=QuestionCategory.TECHNICAL,
                difficulty=DifficultyLevel.INTERMEDIATE,
                expected_keywords=["simple", "explain", "example", "analogy", "understand", "clear"],
                follow_up_questions=["How do you ensure the person truly understood your explanation?"]
            ),
            Question(
                id="in_tc_002",
                text="How do you approach debugging or solving a technical problem?",
                category=QuestionCategory.TECHNICAL,
                difficulty=DifficultyLevel.INTERMEDIATE,
                expected_keywords=["analyze", "debug", "systematic", "test", "solution", "root cause"],
                follow_up_questions=["Can you walk me through a specific example?"]
            ),
        ])
        
        # ==================== ADVANCED LEVEL ====================
        
        # Advanced - Problem Solving
        questions.extend([
            Question(
                id="ad_ps_001",
                text="Describe a time when you had to make a critical decision with incomplete information.",
                category=QuestionCategory.PROBLEM_SOLVING,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["analyze", "risk", "decision", "judgment", "outcome", "data", "intuition"],
                follow_up_questions=["How did the decision turn out? What would you do differently?"]
            ),
            Question(
                id="ad_ps_002",
                text="Tell me about a time when you identified and solved a problem before it escalated.",
                category=QuestionCategory.PROBLEM_SOLVING,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["proactive", "identify", "prevent", "analyze", "solution", "initiative"],
                follow_up_questions=["How do you typically identify potential problems early?"]
            ),
            Question(
                id="ad_ps_003",
                text="How would you approach a project that seems impossible to complete on time?",
                category=QuestionCategory.PROBLEM_SOLVING,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["prioritize", "negotiate", "resource", "creative", "communicate", "alternative"],
                follow_up_questions=["Have you ever successfully turned around a failing project?"]
            ),
        ])
        
        # Advanced - Behavioral (Leadership)
        questions.extend([
            Question(
                id="ad_bh_001",
                text="Describe a time when you had to lead a team through a difficult situation.",
                category=QuestionCategory.BEHAVIORAL,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["lead", "team", "challenge", "motivated", "communication", "result"],
                follow_up_questions=["What leadership style do you find most effective?"]
            ),
            Question(
                id="ad_bh_002",
                text="Tell me about a time when you had to give difficult feedback to a team member.",
                category=QuestionCategory.BEHAVIORAL,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["feedback", "constructive", "honest", "supportive", "improvement", "respectful"],
                follow_up_questions=["How did the person respond to your feedback?"]
            ),
            Question(
                id="ad_bh_003",
                text="Describe a situation where you had to manage conflicting stakeholder interests.",
                category=QuestionCategory.BEHAVIORAL,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["stakeholder", "balance", "negotiate", "communicate", "compromise", "solution"],
                follow_up_questions=["How do you typically identify and manage stakeholder expectations?"]
            ),
        ])
        
        # Advanced - Technical (In-depth)
        questions.extend([
            Question(
                id="ad_tc_001",
                text="How do you ensure the scalability and maintainability of your work?",
                category=QuestionCategory.TECHNICAL,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["scalable", "maintainable", "design", "documentation", "testing", "standards"],
                follow_up_questions=["Can you give me a specific example from your past work?"]
            ),
            Question(
                id="ad_tc_002",
                text="Describe a time when you introduced a new process or technology that improved efficiency.",
                category=QuestionCategory.TECHNICAL,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["improve", "efficiency", "innovation", "implement", "result", "change"],
                follow_up_questions=["How did you gain buy-in from your team or management?"]
            ),
            Question(
                id="ad_tc_003",
                text="How do you balance technical debt with delivering new features?",
                category=QuestionCategory.TECHNICAL,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["balance", "priority", "technical debt", "refactor", "sustainable", "strategy"],
                follow_up_questions=["How do you communicate technical debt to non-technical stakeholders?"]
            ),
        ])
        
        # Advanced - Situational (Complex)
        questions.extend([
            Question(
                id="ad_st_001",
                text="If you discovered that a company policy contradicted what was best for a client, how would you handle it?",
                category=QuestionCategory.SITUATIONAL,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["ethics", "communicate", "escalate", "solution", "policy", "client"],
                follow_up_questions=["How do you balance company and client interests?"]
            ),
            Question(
                id="ad_st_002",
                text="How would you handle a situation where your team consistently misses deadlines despite your best efforts?",
                category=QuestionCategory.SITUATIONAL,
                difficulty=DifficultyLevel.ADVANCED,
                expected_keywords=["analyze", "root cause", "communicate", "adjust", "support", "accountability"],
                follow_up_questions=["What preventive measures would you put in place?"]
            ),
        ])
        
        return questions
    
    def get_questions_by_difficulty(self, difficulty: DifficultyLevel) -> List[Question]:
        """Get all questions for a specific difficulty level."""
        return [q for q in self.questions if q.difficulty == difficulty]
    
    def get_questions_by_category(self, category: QuestionCategory) -> List[Question]:
        """Get all questions for a specific category."""
        return [q for q in self.questions if q.category == category]
    
    def get_question_by_id(self, question_id: str) -> Question:
        """Get a specific question by ID."""
        for q in self.questions:
            if q.id == question_id:
                return q
        return None
    
    def get_mixed_questions(self, difficulty: DifficultyLevel, count: int) -> List[Question]:
        """Get a mixed set of questions from different categories."""
        import random
        
        available_questions = self.get_questions_by_difficulty(difficulty)
        
        # Group by category
        by_category: Dict[QuestionCategory, List[Question]] = {}
        for q in available_questions:
            if q.category not in by_category:
                by_category[q.category] = []
            by_category[q.category].append(q)
        
        selected = []
        categories = list(by_category.keys())
        
        # Select questions evenly from categories
        while len(selected) < count and any(by_category.values()):
            for cat in categories:
                if by_category.get(cat) and len(selected) < count:
                    q = random.choice(by_category[cat])
                    selected.append(q)
                    by_category[cat].remove(q)
        
        random.shuffle(selected)
        return selected


# Global question bank instance
question_bank = QuestionBank()
