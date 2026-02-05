/**
 * AI Voice Assistant - Virtual HR Interview System
 * Main Application JavaScript
 */

// ==================== Configuration ====================
const API_BASE_URL = window.location.origin;

// ==================== State Management ====================
const state = {
    sessionId: null,
    candidateName: '',
    currentQuestion: null,
    totalQuestions: 0,
    questionsAnswered: 0,
    isRecording: false,
    recognition: null,
    synthesis: window.speechSynthesis,
    responseStartTime: null
};

// ==================== DOM Elements ====================
const elements = {
    // Screens
    welcomeScreen: document.getElementById('welcome-screen'),
    interviewScreen: document.getElementById('interview-screen'),
    resultsScreen: document.getElementById('results-screen'),
    
    // Welcome Screen
    startForm: document.getElementById('start-form'),
    candidateName: document.getElementById('candidate-name'),
    difficultyLevel: document.getElementById('difficulty-level'),
    numQuestions: document.getElementById('num-questions'),
    
    // Interview Screen
    currentQuestionNum: document.getElementById('current-question-num'),
    totalQuestionsDisplay: document.getElementById('total-questions'),
    displayName: document.getElementById('display-name'),
    progressFill: document.getElementById('progress-fill'),
    questionCategory: document.getElementById('question-category'),
    questionText: document.getElementById('question-text'),
    responseInput: document.getElementById('response-input'),
    charCount: document.getElementById('char-count'),
    speakingIndicator: document.getElementById('speaking-indicator'),
    listeningIndicator: document.getElementById('listening-indicator'),
    feedbackPanel: document.getElementById('feedback-panel'),
    quickScore: document.getElementById('quick-score'),
    quickFeedback: document.getElementById('quick-feedback'),
    
    // Buttons
    btnSpeakQuestion: document.getElementById('btn-speak-question'),
    btnVoiceInput: document.getElementById('btn-voice-input'),
    btnSubmitAnswer: document.getElementById('btn-submit-answer'),
    btnSkip: document.getElementById('btn-skip'),
    btnNextQuestion: document.getElementById('btn-next-question'),
    btnNewInterview: document.getElementById('btn-new-interview'),
    btnDownloadReport: document.getElementById('btn-download-report'),
    
    // Results Screen
    gradeCircle: document.getElementById('grade-circle'),
    resultPercentage: document.getElementById('result-percentage'),
    resultGrade: document.getElementById('result-grade'),
    resultName: document.getElementById('result-name'),
    questionsAnswered: document.getElementById('questions-answered'),
    totalScore: document.getElementById('total-score'),
    overallFeedback: document.getElementById('overall-feedback'),
    strengthsList: document.getElementById('strengths-list'),
    improvementsList: document.getElementById('improvements-list'),
    recommendationsList: document.getElementById('recommendations-list'),
    detailedList: document.getElementById('detailed-list'),
    
    // Loading & Toasts
    loadingOverlay: document.getElementById('loading-overlay'),
    toastContainer: document.getElementById('toast-container')
};

// ==================== Initialization ====================
document.addEventListener('DOMContentLoaded', () => {
    initSpeechRecognition();
    bindEventListeners();
});

function initSpeechRecognition() {
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        state.recognition = new SpeechRecognition();
        state.recognition.continuous = true;
        state.recognition.interimResults = true;
        state.recognition.lang = 'en-US';
        
        state.recognition.onresult = handleSpeechResult;
        state.recognition.onerror = handleSpeechError;
        state.recognition.onend = handleSpeechEnd;
    } else {
        console.warn('Speech recognition not supported');
        if (elements.btnVoiceInput) {
            elements.btnVoiceInput.disabled = true;
            elements.btnVoiceInput.title = 'Speech recognition not supported in this browser';
        }
    }
}

function bindEventListeners() {
    // Start Form
    elements.startForm.addEventListener('submit', handleStartInterview);
    
    // Interview Controls
    elements.btnSpeakQuestion.addEventListener('click', speakQuestion);
    elements.btnVoiceInput.addEventListener('mousedown', startVoiceInput);
    elements.btnVoiceInput.addEventListener('mouseup', stopVoiceInput);
    elements.btnVoiceInput.addEventListener('mouseleave', stopVoiceInput);
    elements.btnVoiceInput.addEventListener('touchstart', (e) => { e.preventDefault(); startVoiceInput(); });
    elements.btnVoiceInput.addEventListener('touchend', (e) => { e.preventDefault(); stopVoiceInput(); });
    elements.btnSubmitAnswer.addEventListener('click', handleSubmitAnswer);
    elements.btnSkip.addEventListener('click', handleSkipQuestion);
    elements.btnNextQuestion.addEventListener('click', handleNextQuestion);
    
    // Results Controls
    elements.btnNewInterview.addEventListener('click', handleNewInterview);
    elements.btnDownloadReport.addEventListener('click', handleDownloadReport);
    
    // Text Input
    elements.responseInput.addEventListener('input', updateCharCount);
    elements.responseInput.addEventListener('keydown', handleTextInputKeydown);
}

// ==================== Screen Management ====================
function showScreen(screenName) {
    [elements.welcomeScreen, elements.interviewScreen, elements.resultsScreen].forEach(screen => {
        screen.classList.remove('active');
    });
    
    switch(screenName) {
        case 'welcome':
            elements.welcomeScreen.classList.add('active');
            break;
        case 'interview':
            elements.interviewScreen.classList.add('active');
            break;
        case 'results':
            elements.resultsScreen.classList.add('active');
            break;
    }
}

// ==================== Interview Flow ====================
async function handleStartInterview(e) {
    e.preventDefault();
    
    const candidateName = elements.candidateName.value.trim();
    const difficulty = elements.difficultyLevel.value;
    const numQuestions = parseInt(elements.numQuestions.value);
    
    if (!candidateName) {
        showToast('Please enter your name', 'error');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE_URL}/api/interview/start`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                candidate_name: candidateName,
                difficulty: difficulty,
                num_questions: numQuestions
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.detail || 'Failed to start interview');
        }
        
        // Update state
        state.sessionId = data.session_id;
        state.candidateName = candidateName;
        state.totalQuestions = data.total_questions;
        state.questionsAnswered = 0;
        state.currentQuestion = data.current_question;
        
        // Update UI
        elements.displayName.textContent = candidateName;
        elements.totalQuestionsDisplay.textContent = state.totalQuestions;
        
        // Show interview screen
        showScreen('interview');
        displayQuestion(data.current_question);
        
        showToast('Interview started! Good luck!', 'success');
        
        // Speak the first question
        setTimeout(() => speakQuestion(), 500);
        
    } catch (error) {
        showToast(error.message, 'error');
    } finally {
        showLoading(false);
    }
}

function displayQuestion(question) {
    state.currentQuestion = question;
    state.responseStartTime = Date.now();
    
    elements.currentQuestionNum.textContent = question.question_number;
    elements.questionCategory.textContent = formatCategory(question.category);
    elements.questionText.textContent = question.text;
    elements.responseInput.value = '';
    elements.charCount.textContent = '0';
    
    // Update progress
    const progress = ((question.question_number - 1) / state.totalQuestions) * 100;
    elements.progressFill.style.width = `${progress}%`;
    
    // Hide feedback panel
    elements.feedbackPanel.classList.remove('active');
    
    // Enable input
    elements.responseInput.disabled = false;
    elements.btnSubmitAnswer.disabled = false;
    elements.btnSkip.disabled = false;
}

async function handleSubmitAnswer() {
    const answerText = elements.responseInput.value.trim();
    
    if (!answerText) {
        showToast('Please provide an answer before submitting', 'error');
        return;
    }
    
    const responseTime = (Date.now() - state.responseStartTime) / 1000;
    
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE_URL}/api/interview/answer`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                session_id: state.sessionId,
                question_id: state.currentQuestion.id,
                answer_text: answerText,
                response_time_seconds: responseTime
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.detail || 'Failed to submit answer');
        }
        
        state.questionsAnswered++;
        
        // Show feedback
        showQuickFeedback(data.evaluation);
        
        if (data.is_interview_complete) {
            // Wait a moment then show results
            setTimeout(() => completeInterview(), 2000);
        } else {
            // Store next question
            state.currentQuestion = data.next_question;
        }
        
    } catch (error) {
        showToast(error.message, 'error');
    } finally {
        showLoading(false);
    }
}

function showQuickFeedback(evaluation) {
    elements.quickScore.textContent = `${evaluation.score}/10`;
    elements.quickFeedback.textContent = evaluation.feedback;
    elements.feedbackPanel.classList.add('active');
    
    // Disable input during feedback
    elements.responseInput.disabled = true;
    elements.btnSubmitAnswer.disabled = true;
    elements.btnSkip.disabled = true;
    
    // Speak feedback
    speak(evaluation.feedback);
}

function handleNextQuestion() {
    if (state.currentQuestion) {
        displayQuestion(state.currentQuestion);
        setTimeout(() => speakQuestion(), 300);
    }
}

function handleSkipQuestion() {
    // Submit empty answer with special marker
    elements.responseInput.value = "[Question skipped - No answer provided]";
    handleSubmitAnswer();
}

async function completeInterview() {
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE_URL}/api/interview/${state.sessionId}/complete`, {
            method: 'POST'
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.detail || 'Failed to complete interview');
        }
        
        displayResults(data.result);
        showScreen('results');
        
    } catch (error) {
        showToast(error.message, 'error');
    } finally {
        showLoading(false);
    }
}

function displayResults(result) {
    // Header
    elements.resultPercentage.textContent = `${Math.round(result.percentage_score)}%`;
    elements.resultGrade.textContent = result.grade.split(' ')[0];
    elements.resultName.textContent = result.candidate_name;
    
    // Update grade circle color based on score
    const percentage = result.percentage_score;
    let gradientColors;
    if (percentage >= 75) {
        gradientColors = 'linear-gradient(135deg, #10B981, #059669)';
    } else if (percentage >= 50) {
        gradientColors = 'linear-gradient(135deg, #F59E0B, #D97706)';
    } else {
        gradientColors = 'linear-gradient(135deg, #EF4444, #DC2626)';
    }
    elements.gradeCircle.style.background = gradientColors;
    
    // Summary
    elements.questionsAnswered.textContent = `${result.total_questions}/${result.total_questions}`;
    elements.totalScore.textContent = `${result.total_score}/${result.max_possible_score}`;
    
    // Feedback
    elements.overallFeedback.textContent = result.overall_feedback;
    
    // Strengths
    elements.strengthsList.innerHTML = result.strengths.length > 0 
        ? result.strengths.map(s => `<li>${s}</li>`).join('')
        : '<li>Complete more questions to identify strengths</li>';
    
    // Improvements
    elements.improvementsList.innerHTML = result.areas_for_improvement.length > 0
        ? result.areas_for_improvement.map(i => `<li>${i}</li>`).join('')
        : '<li>Great job! Keep up the good work</li>';
    
    // Recommendations
    elements.recommendationsList.innerHTML = result.recommendations.length > 0
        ? result.recommendations.map(r => `<li>${r}</li>`).join('')
        : '<li>Continue practicing to maintain your skills</li>';
    
    // Detailed evaluations
    elements.detailedList.innerHTML = result.detailed_evaluations.map((eval, index) => `
        <div class="detail-item">
            <div class="detail-item-header">
                <strong>Question ${index + 1}</strong>
                <span class="detail-score">${eval.score}/10</span>
            </div>
            <p>${eval.feedback}</p>
        </div>
    `).join('');
    
    // Store result for download
    state.lastResult = result;
}

function handleNewInterview() {
    // Reset state
    state.sessionId = null;
    state.currentQuestion = null;
    state.questionsAnswered = 0;
    state.lastResult = null;
    
    // Reset form
    elements.startForm.reset();
    
    showScreen('welcome');
}

function handleDownloadReport() {
    if (!state.lastResult) {
        showToast('No results to download', 'error');
        return;
    }
    
    const result = state.lastResult;
    
    // Generate report text
    const report = `
================================================================================
                    AI VOICE ASSISTANT - INTERVIEW REPORT
================================================================================

Candidate Name: ${result.candidate_name}
Date: ${new Date().toLocaleDateString()}
Time: ${new Date().toLocaleTimeString()}

--------------------------------------------------------------------------------
                              OVERALL RESULTS
--------------------------------------------------------------------------------

Total Score: ${result.total_score} / ${result.max_possible_score}
Percentage: ${result.percentage_score}%
Grade: ${result.grade}

Questions Answered: ${result.total_questions}

--------------------------------------------------------------------------------
                             OVERALL FEEDBACK
--------------------------------------------------------------------------------

${result.overall_feedback}

--------------------------------------------------------------------------------
                               STRENGTHS
--------------------------------------------------------------------------------

${result.strengths.map((s, i) => `${i + 1}. ${s}`).join('\n')}

--------------------------------------------------------------------------------
                         AREAS FOR IMPROVEMENT
--------------------------------------------------------------------------------

${result.areas_for_improvement.map((a, i) => `${i + 1}. ${a}`).join('\n')}

--------------------------------------------------------------------------------
                            RECOMMENDATIONS
--------------------------------------------------------------------------------

${result.recommendations.map((r, i) => `${i + 1}. ${r}`).join('\n')}

--------------------------------------------------------------------------------
                      QUESTION-BY-QUESTION ANALYSIS
--------------------------------------------------------------------------------

${result.detailed_evaluations.map((e, i) => `
Question ${i + 1}:
  Score: ${e.score}/10
  Feedback: ${e.feedback}
`).join('\n')}

================================================================================
                    Thank you for using AI Voice Assistant!
================================================================================
    `.trim();
    
    // Create and download file
    const blob = new Blob([report], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `interview_report_${result.candidate_name.replace(/\s+/g, '_')}_${Date.now()}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    
    showToast('Report downloaded successfully', 'success');
}

// ==================== Speech Functions ====================
function speakQuestion() {
    if (state.currentQuestion) {
        speak(state.currentQuestion.text);
    }
}

function speak(text) {
    // Cancel any ongoing speech
    state.synthesis.cancel();
    
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.rate = 0.9;
    utterance.pitch = 1;
    utterance.volume = 1;
    
    utterance.onstart = () => {
        elements.speakingIndicator.classList.add('active');
    };
    
    utterance.onend = () => {
        elements.speakingIndicator.classList.remove('active');
    };
    
    state.synthesis.speak(utterance);
}

function startVoiceInput() {
    if (!state.recognition || state.isRecording) return;
    
    try {
        state.isRecording = true;
        state.recognition.start();
        
        elements.btnVoiceInput.classList.add('recording');
        elements.listeningIndicator.classList.add('active');
        
    } catch (error) {
        console.error('Error starting speech recognition:', error);
        showToast('Could not start voice input', 'error');
    }
}

function stopVoiceInput() {
    if (!state.recognition || !state.isRecording) return;
    
    state.isRecording = false;
    state.recognition.stop();
    
    elements.btnVoiceInput.classList.remove('recording');
    elements.listeningIndicator.classList.remove('active');
}

function handleSpeechResult(event) {
    let finalTranscript = '';
    let interimTranscript = '';
    
    for (let i = event.resultIndex; i < event.results.length; i++) {
        const transcript = event.results[i][0].transcript;
        if (event.results[i].isFinal) {
            finalTranscript += transcript + ' ';
        } else {
            interimTranscript += transcript;
        }
    }
    
    if (finalTranscript) {
        elements.responseInput.value += finalTranscript;
        updateCharCount();
    }
}

function handleSpeechError(event) {
    console.error('Speech recognition error:', event.error);
    if (event.error !== 'no-speech' && event.error !== 'aborted') {
        showToast(`Speech recognition error: ${event.error}`, 'error');
    }
    stopVoiceInput();
}

function handleSpeechEnd() {
    if (state.isRecording) {
        // Restart if still recording (continuous mode)
        try {
            state.recognition.start();
        } catch (e) {
            stopVoiceInput();
        }
    }
}

// ==================== Utility Functions ====================
function updateCharCount() {
    const count = elements.responseInput.value.length;
    elements.charCount.textContent = count;
}

function handleTextInputKeydown(e) {
    // Submit on Ctrl+Enter
    if (e.ctrlKey && e.key === 'Enter') {
        handleSubmitAnswer();
    }
}

function formatCategory(category) {
    const categories = {
        'behavioral': 'Behavioral',
        'technical': 'Technical',
        'situational': 'Situational',
        'hr_general': 'HR General',
        'problem_solving': 'Problem Solving'
    };
    return categories[category] || category;
}

function showLoading(show) {
    if (show) {
        elements.loadingOverlay.classList.add('active');
    } else {
        elements.loadingOverlay.classList.remove('active');
    }
}

function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.innerHTML = `
        <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'exclamation-circle' : 'info-circle'}"></i>
        <span>${message}</span>
    `;
    
    elements.toastContainer.appendChild(toast);
    
    setTimeout(() => {
        toast.style.animation = 'slideInRight 0.3s reverse forwards';
        setTimeout(() => toast.remove(), 300);
    }, 4000);
}
