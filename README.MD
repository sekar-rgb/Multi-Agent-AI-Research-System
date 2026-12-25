# Multi-Agent AI Research System

An intelligent AI-powered research platform that automates web research, content analysis, fact-checking, summarization, and professional report generation using a multi-agent architecture.

The system uses **LangGraph** to coordinate specialized AI agents, **OpenRouter** to access large language models, and **Tavily** to retrieve relevant information from the web. It provides a user-friendly React interface and a FastAPI backend for managing research workflows.

---

## Overview

Researching a topic manually often requires visiting multiple websites, collecting information, checking facts, organizing findings, and preparing reports.

The Multi-Agent AI Research System simplifies this process by dividing the research workflow into specialized tasks handled by individual AI agents.

Users can enter a research topic or provide a website URL. The system processes the information through a coordinated workflow and generates structured research reports in PDF and Word formats.

## Key Features

- **Multi-Agent Architecture:** Uses specialized AI agents to perform different research tasks.
- **Automated Web Research:** Collects relevant information from the internet using Tavily.
- **AI-Powered Analysis:** Analyzes collected information and identifies important findings.
- **Fact Verification:** Performs an additional fact-checking stage to review research findings.
- **Intelligent Summarization:** Generates clear and structured summaries.
- **Website Research:** Crawls website content and processes information for research.
- **PDF Report Generation:** Creates downloadable PDF research reports.
- **Word Report Generation:** Generates editable Microsoft Word documents.
- **Research History:** Stores previous research records using SQLite.
- **Real-Time Progress Updates:** Supports streaming research progress through Server-Sent Events (SSE).
- **Modern User Interface:** Provides a React-based interface for interacting with the research system.

---

## How It Works

The system follows a sequential multi-agent workflow coordinated using LangGraph.

### Research Workflow

**1. User Input**

The user enters a research topic or submits a website URL through the frontend.

**2. Research Agent**

Collects relevant information and research sources using Tavily.

**3. Analysis Agent**

Processes the collected information, identifies important points, and organizes the findings.

**4. Fact-Checking Agent**

Reviews the collected information and checks the consistency of the research findings.

**5. Summarization Agent**

Converts the analyzed information into a structured and readable summary.

**6. Report Generation Agent**

Generates professional research reports in PDF and Word formats.

**7. Database Storage**

Stores research details and report information in an SQLite database for future access.

### Workflow Architecture

```text
             User Input
                 |
                 v
          React Frontend
                 |
                 v
           FastAPI Backend
                 |
                 v
          LangGraph Workflow
                 |
                 v
           Research Agent
                 |
                 v
           Analysis Agent
                 |
                 v
         Fact-Checking Agent
                 |
                 v
         Summarization Agent
                 |
                 v
          Report Generation
             /       \
            v         v
        PDF Report  Word Report
             \       /
                 |
                 v
           SQLite Database
                 |
                 v
         Research History
```

---

## Website Research Workflow

The system also supports research based on website URLs.

The website research workflow follows these stages:

1. Accepts a website URL from the user.
2. Crawls and collects website content.
3. Processes the extracted content.
4. Analyzes the collected information.
5. Performs fact-checking.
6. Generates a structured summary.
7. Creates PDF and Word research reports.

This allows users to generate research reports based on website content without manually collecting information.

---

## Technology Stack

### Frontend
- React 19
- JavaScript
- Vite 8
- HTML5
- CSS3

### Backend
- Python 3.11
- FastAPI
- Uvicorn
- Pydantic

### AI and Agent Framework
- LangGraph
- LangChain
- OpenRouter
- Large Language Models (LLMs)

### Research and Data Processing
- Tavily Search API
- Website Crawling
- Python

### Report Generation
- ReportLab (PDF)
- python-docx (Word)

### Database
- SQLite

### Development Tools
- Visual Studio Code
- Git
- GitHub
- Postman / Swagger UI

---

## Project Structure

```text
Multi-Agent-AI-Research-System/
│
├── backend/
│   ├── agents/
│   │   ├── research_agent.py
│   │   ├── analysis_agent.py
│   │   ├── fact_check_agent.py
│   │   ├── summarization_agent.py
│   │   ├── report_agent.py
│   │   └── docx_report_agent.py
│   │
│   ├── database/
│   │   ├── db.py
│   │   └── __init__.py
│   │
│   ├── tools/
│   │   └── website_crawler.py
│   │
│   ├── workflow/
│   │   ├── graph.py
│   │   └── website_graph.py
│   │
│   ├── main.py
│   ├── test_openrouter.py
│   └── test_tavily.py
│
├── database/
│   └── research_history.db
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
│
├── generated_reports/
├── uploads/
│
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

**Note:** Runtime-generated files such as database files, uploaded files, generated reports, environment variables, and virtual environments are excluded from Git tracking.

---

## Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

Make sure the following tools are installed:

- Python 3.11
- Node.js and npm
- Git
- OpenRouter API Key
- Tavily API Key

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd Multi-Agent-AI-Research-System
```

### 2. Create a Python Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=your_openrouter_model
TAVILY_API_KEY=your_tavily_api_key

APP_NAME=Multi-Agent AI Research System
DEBUG=False
```

Replace the placeholder values with your actual API credentials and model name.

**API Services:**

- OpenRouter: https://openrouter.ai/
- Tavily: https://tavily.com/

**Important:** Never upload your `.env` file or expose API keys on GitHub.

### 5. Start the Backend Server

From the project root directory, run:

```bash
uvicorn backend.main:app --reload
```

Backend server:

```text
http://127.0.0.1:8000
```

Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Install Frontend Dependencies

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

### 7. Start the Frontend

```bash
npm run dev
```

Open the Vite development URL displayed in the terminal, usually:

```text
http://localhost:5173
```

The frontend and backend should both be running to use the complete application.

---

## API Endpoints

The FastAPI backend provides the following endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| POST | `/research` | Start topic-based research |
| POST | `/website-research` | Start website-based research |
| POST | `/research/stream` | Stream research progress |
| GET | `/research-history` | Retrieve research history |
| GET | `/research-history/{research_id}` | Retrieve a specific research record |
| DELETE | `/research-history/{research_id}` | Delete a research record |
| GET | `/research-history/{research_id}/download` | Download PDF report |
| GET | `/research-history/{research_id}/download-docx` | Download Word report |
| GET | `/download-report` | Download the latest PDF report |
| GET | `/download-docx` | Download the latest Word report |

For request parameters and response details, refer to the interactive Swagger documentation at `/docs`.

---

## Database

The project uses SQLite to maintain research history.

The database stores research-related information, including:

- Research ID
- Research topic
- Research summary
- Research status
- Report file paths
- Research timestamps

The database is initialized by the backend application.

Generated reports and database records are maintained locally.

---

## Configuration and Security

- Store API credentials in the root `.env` file.
- Do not commit API keys or passwords to GitHub.
- Keep `.env` excluded through `.gitignore`.
- Do not upload the Python virtual environment.
- Do not upload `node_modules`.
- Generated reports and uploaded files are excluded from version control.
- Keep local database files out of the public repository.

---

## Future Improvements

Potential areas for future development include:

- Support for additional LLM providers.
- More advanced research evaluation and source verification.
- Improved agent coordination and workflow optimization.
- Additional document export formats.
- Enhanced research visualization.
- User authentication and access management.
- Cloud deployment and scalable storage.

---

## Learning Outcomes

This project demonstrates practical implementation of:

- Multi-agent AI systems.
- LangGraph workflow orchestration.
- Large Language Model integration.
- Retrieval of web-based information.
- Automated content analysis and summarization.
- Fact-checking workflows.
- REST API development using FastAPI.
- Frontend development using React.
- PDF and Word document generation.
- SQLite database integration.
- Full-stack AI application development.

---

## Author

**Developed as an AI-powered research automation project.**

GitHub: https://github.com/sekar-rgb

---

## License

This project is available for educational and development purposes. Add an appropriate open-source license before distributing it under specific reuse permissions.