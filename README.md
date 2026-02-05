🚀 AI-Powered Business Plan Generator (Multi-Agent System)

This project is a Multi-Agent AI system built using CrewAI, FastAPI, and Next.js that generates a complete startup business plan and pitch deck outline from minimal user input.

It demonstrates modern agent orchestration, hierarchical workflows, and full-stack integration between AI systems and web applications.

📌 Key Features

 🧠 Multi-Agent System (CrewAI)

 📊 Market analysis, financial modeling, risk assessment

 📈 Marketing strategy & go-to-market planning

 📝 Executive summary generation

 🎯 Pitch deck slide outline with chart descriptions

 🌐 FastAPI backend

 ⚛️ Next.js frontend

 🤖 Powered by Gemini 2.5 Flash

 🏗️ System Architecture
```
User (Browser)
   ↓
Next.js Frontend
   ↓
FastAPI Backend
   ↓
CrewAI Orchestrator
   ↓
Specialized AI Agents
```
🤖 AI Agents Overview

Agent	Responsibility
| Agent                    | Responsibility                         |
| ------------------------ | -------------------------------------- |
| Market Analyst           | Industry research, competitors, trends |
| Financial Modeler        | Revenue, expenses, break-even analysis |
| Risk Assessor            | Risk matrix & mitigation strategies    |
| Marketing Strategist     | Go-to-market & acquisition plan        |
| Executive Summary Writer | Concise business overview              |
| Pitch Deck Designer      | Investor slide outline                 |

📁 Project Structure
```
/frontend
  ├── app/
  ├── components/
  ├── lib/
  └── package.json

/backend
  ├── agents/
  ├── tasks/
  ├── tools/
  ├── llm/
  ├── crew.py
  ├── api.py
  ├── main.py        
  └── config.py

requirements.txt
README.md
```
🧩 Backend Overview (FastAPI + CrewAI)

  Core Components

  * agents/ → Defines AI roles and capabilities

  * tasks/ → Defines responsibilities per agent

  * tools/ → External integrations (web search, finance data)

  * crew.py → Orchestrates the workflow

  * api.py → Exposes /api/generate-plan

  * main.py → Optional CLI runner (testing only)

🌐 Frontend Overview (Next.js)

  * Startup input form

  * API integration with loading & error handling

  * Result viewer for long AI outputs

  * Modular component structure

⚙️ Environment Setup

  1️⃣ Clone the repository
```
git clone https://github.com/your-username/ai-business-plan-generator.git
cd ai-business-plan-generator
```
  2️⃣ Backend Setup
```
cd backend
python -m venv venv
venv\Scripts\activate    # Windows
pip install -r ../requirements.txt
```

Create .env file:
```
GOOGLE_API_KEY=your_gemini_api_key
SERPER_API_KEY=your_serper_key
```

Run FastAPI server:
```
uvicorn api:app --reload
```

Backend runs at:
```
http://localhost:8000
```
3️⃣ Frontend Setup
```
cd frontend
npm install
npm run dev
```

Frontend runs at:
```
http://localhost:3000
```
 
🔁 API Endpoint

  POST /api/generate-plan

  Request Body
```
{
  "business_idea": "AI-powered resume screening platform",
  "target_market": "Startups and HR teams",
  "budget": "$50,000"
}
```

Response
```
{
  "result": "Complete business plan content..."
}
```
🧪 Optional CLI Testing

  You can test CrewAI without the API:
```
cd backend
python main.py

```
This is useful for:

  * Debugging agents

  * Verifying task orchestration

  * Assignment demonstrations

🛠️ Technologies Used

  * CrewAI – Multi-agent orchestration

  * FastAPI – Backend API

  * Next.js – Frontend UI

  * Gemini 2.5 Flash – LLM

  * Serper.dev – Web search

  * Python 3.10+

  * TypeScript

🎓 Educational Value

  This project demonstrates:

  * Multi-agent AI design

  * Hierarchical and parallel agent workflows

  * Real-world AI system integration

  * Clean backend/frontend separation

  * Production-ready architecture

📌 Notes

  * .env and venv are intentionally ignored

  * main.py is optional and not required in production
