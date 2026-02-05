# 🎙️ AI Voice Assistant - Virtual HR Interview System

An AI-powered Voice Assistant that simulates real Human Resource (HR) interviews. The system interacts with candidates through voice, asks intelligent questions based on difficulty level, evaluates responses, and provides structured performance feedback.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## ✅ Project Status: **COMPLETE & READY TO USE**

---

## 📌 Features

### 🎤 Voice-Based Interaction
- **Speech Recognition**: Speak your answers using the Web Speech API
- **Text-to-Speech**: Listen to questions read aloud by the AI assistant
- **Hands-free Experience**: Real interview-like interaction

### 📊 Difficulty Levels
| Level | Description |
|-------|-------------|
| 🟢 Beginner | Basic HR and technical questions |
| 🟡 Intermediate | Conceptual and situational questions |
| 🔴 Advanced | In-depth technical and problem-solving questions |

### 🧠 Adaptive Question Flow
- Dynamic question selection based on candidate performance
- Questions from multiple categories (Behavioral, Technical, Situational, HR General, Problem-Solving)

### 📈 Performance Evaluation
- Real-time feedback after each answer
- Comprehensive final report with scores, grades, and recommendations

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- Modern web browser (Chrome, Edge, Firefox) with microphone access

### Installation

1. **Navigate to project folder**
   ```bash
   cd HR_AI
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python run.py
   ```

5. **Open your browser**
   Navigate to: `http://localhost:8000`

---

## 📁 Project Structure

```
HR_AI/
├── backend/
│   ├── __init__.py
│   ├── main.py              # FastAPI application & routes
│   ├── config.py            # Configuration settings
│   ├── models.py            # Pydantic data models
│   ├── questions_bank.py    # Question database
│   ├── evaluation_engine.py # Response evaluation logic
│   ├── interview_manager.py # Session management
│   └── speech_service.py    # Speech utilities
├── frontend/
│   ├── index.html           # Main HTML page
│   ├── styles.css           # Styling
│   └── app.js               # Frontend JavaScript
├── requirements.txt         # Python dependencies
├── run.py                   # Application entry point
├── .env.example             # Environment variables template
└── README.md                # Documentation
```

---

## 🔧 API Endpoints

### Interview Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/interview/start` | Start a new interview session |
| POST | `/api/interview/answer` | Submit an answer |
| GET | `/api/interview/{session_id}/status` | Get session status |
| POST | `/api/interview/{session_id}/complete` | Complete interview |

### Utility Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/difficulty-levels` | Get available difficulty levels |
| GET | `/api/health` | Health check |

---

## 💡 Usage Guide

### Starting an Interview
1. Enter your name
2. Select difficulty level
3. Choose number of questions (3-10)
4. Click "Start Interview"

### Answering Questions
- **Type** your response in the text area
- **Or speak** by holding the microphone button
- Click **"Listen to Question"** to hear it read aloud

### Tips for Better Scores
- Use the **STAR method** (Situation, Task, Action, Result)
- Provide **specific examples** from your experience
- Include **quantifiable metrics** when possible
- Be **concise but detailed**

---

## 🧪 Technical Stack

### Backend
- **FastAPI**: High-performance Python web framework
- **Pydantic**: Data validation and serialization
- **Uvicorn**: ASGI server

### Frontend
- **Vanilla JavaScript**: No framework dependencies
- **Web Speech API**: Browser-native speech recognition/synthesis
- **CSS3**: Modern responsive design

### Evaluation Algorithm
Scores based on:
- **Keyword Matching** (30%): Relevant terminology
- **Response Length** (20%): Adequate detail
- **Structure** (25%): STAR method organization
- **Clarity** (25%): Coherence and specificity

---

## 📄 License

This project is licensed under the MIT License.

---

**Made with ❤️ for better interview preparation**
