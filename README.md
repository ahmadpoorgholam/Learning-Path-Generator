# Learning Path Generator

AI-powered learning path generator that breaks down any skill into sequenced, actionable steps with on-demand detail expansion.

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      User Interface                         │
│                   React + Vite + CSS                        │
│                      (Port 3000)                            │
└────────────────────────┬────────────────────────────────────┘
                         │ REST API (JSON)
┌────────────────────────▼────────────────────────────────────┐
│                   FastAPI Backend                           │
│               - Route Handling                              │
│               - Prompt Engineering                          │
│               - Response Validation                         │
│                      (Port 8000)                            │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP Requests
┌────────────────────────▼────────────────────────────────────┐
│                    OpenAI GPT-4o                            │
│               - Path Generation                             │
│               - Step Expansion                              │
└─────────────────────────────────────────────────────────────┘
```

**Data Flow:**
1. User submits learning goal → Backend → OpenAI (structured prompt) → JSON Response → Validation → Frontend renders interactive cards
2. User expands step → Backend → OpenAI (expansion prompt) → Markdown response → Rendered in card

## Technology Stack

**Backend:**
- FastAPI 0.104.1 - Python web framework
- OpenAI API (GPT-4o) - AI path generation
- Pydantic - Data validation
- Uvicorn - ASGI server

**Frontend:**
- React 18.2.0 - UI library
- Vite 5.0.0 - Build tool
- react-markdown - Markdown rendering

## Project Structure

```
learning-path-generator/
├── backend/
│   ├── app/
│   │   ├── models.py           # Pydantic data models
│   │   ├── prompts.py          # OpenAI prompt templates
│   │   ├── routers/
│   │   │   └── paths.py        # API endpoints
│   │   └── main.py             # FastAPI app
│   ├── tests/                  # Backend tests (51 tests, 97% coverage)
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example            # Environment template
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── GoalInput.jsx       # Input form
│   │   │   ├── PathView.jsx        # Path container
│   │   │   ├── StepCard.jsx        # Step card with expand
│   │   │   ├── ExpandedDetail.jsx  # Markdown renderer
│   │   │   └── ProgressBar.jsx     # Progress indicator
│   │   ├── services/
│   │   │   └── api.js              # Backend API client
│   │   ├── App.jsx                 # Root component
│   │   ├── App.css                 # Component styles
│   │   └── index.css               # Global styles
│   ├── package.json
│   └── Dockerfile
│
└── docker-compose.yml
```

## Quick Setup

### Option 1: Docker (Recommended)

**Prerequisites:**
- Docker and Docker Compose
- OpenAI API key ([Get one](https://platform.openai.com/api-keys))

**Steps:**
```bash
# 1. Set up environment
cp backend/.env.example backend/.env
# Edit backend/.env and add: OPENAI_API_KEY=sk-your-key-here

# 2. Start the app
docker-compose up --build
```

**Access:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

**Stop:**
```bash
docker-compose down
```

---

### Option 2: Manual Setup

**Prerequisites:**
- Python 3.9+
- Node.js 18+
- OpenAI API key

**Backend (Terminal 1):**
```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env and add your OpenAI API key

# Start server
uvicorn app.main:app --reload
```

**Frontend (Terminal 2):**
```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

**Access:**
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

## API Documentation

### POST /api/generate-path

Generate a structured learning path from a goal.

**Request:**
```json
{
  "goal": "Learn Python for data analysis",
  "context": "I have basic programming knowledge"  // optional
}
```

**Response:**
```json
{
  "path_id": "uuid-here",
  "title": "Learning Path: Python for Data Analysis",
  "total_hours": 65,
  "steps": [
    {
      "id": "step-1",
      "title": "Python Fundamentals",
      "description": "Master core Python syntax and data structures...",
      "estimated_hours": 15,
      "category": "fundamentals",
      "prerequisites": []
    }
  ]
}
```

### POST /api/expand-step

Get detailed breakdown of a specific step.

**Request:**
```json
{
  "step_title": "Python Fundamentals",
  "step_description": "Master core Python syntax..."
}
```

**Response:**
```json
{
  "content": "## Subtasks\n1. Complete Python basics...\n\n## Resources\n- Python.org tutorial..."
}
```

## Features

- **AI-Powered Generation** - GPT-4 creates structured learning sequences
- **Progressive Disclosure** - Expand only the details you need
- **Progress Tracking** - Check off completed steps with visual progress bar
- **Time Estimates** - Realistic hour estimates for each step
- **Category Badges** - Visual tags (Fundamentals, Practice, Projects)
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Session-Based** - No signup required

## Environment Variables

**Backend (.env):**
```env
OPENAI_API_KEY=sk-your-key-here
```

**Frontend (optional):**
```env
VITE_API_URL=http://localhost:8000/api
```

---

Built with FastAPI, React, and OpenAI GPT-4o , happy review :)
