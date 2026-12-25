# 🤖 Multi-Agent AI Research System

\<p align="center">
&#x20; \<strong>An intelligent AI-powered research automation platform built with LangGraph, FastAPI, React, OpenRouter, and Tavily.\</strong>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.11-blue?logo=python](https://img.shields.io/badge/Python-3.11-blue?logo=python)" alt="Python">
&#x20; \<img src="[https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)" alt="FastAPI">
&#x20; \<img src="[https://img.shields.io/badge/React-19-61DAFB?logo=react](https://img.shields.io/badge/React-19-61DAFB?logo=react)" alt="React">
&#x20; \<img src="[https://img.shields.io/badge/LangGraph-Agent%20Workflow-purple](https://img.shields.io/badge/LangGraph-Agent%20Workflow-purple)" alt="LangGraph">
&#x20; \<img src="[https://img.shields.io/badge/OpenRouter-LLM-orange](https://img.shields.io/badge/OpenRouter-LLM-orange)" alt="OpenRouter">
&#x20; \<img src="[https://img.shields.io/badge/Tavily-Web%20Research-green](https://img.shields.io/badge/Tavily-Web%20Research-green)" alt="Tavily">
&#x20; \<img src="[https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite](https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite)" alt="SQLite">
\</p>

\<p align="center">
&#x20; \<a href="[https://multi-agent-ai-research-system-delta.vercel.app/](https://multi-agent-ai-research-system-delta.vercel.app/)">
&#x20;   \<strong>🚀 Live Application\</strong>
&#x20; \</a>
&#x20; \&nbsp; | \&nbsp;
&#x20; \<a href="[https://multi-agent-ai-research-system-6u6z.onrender.com/docs](https://multi-agent-ai-research-system-6u6z.onrender.com/docs)">
&#x20;   \<strong>📚 API Documentation\</strong>
&#x20; \</a>
\</p>

---

## 🚀 Live Deployment

The Multi-Agent AI Research System is deployed and accessible online.

| Component         | Deployment      | Link                                                                                    |
| ----------------- | --------------- | --------------------------------------------------------------------------------------- |
| Frontend          | Vercel          | [Open Application](https://multi-agent-ai-research-system-delta.vercel.app/)            |
| Backend           | Render          | [Backend API](https://multi-agent-ai-research-system-6u6z.onrender.com)                 |
| API Documentation | FastAPI Swagger | [View API Docs](https://multi-agent-ai-research-system-6u6z.onrender.com/docs)          |
| Health Check      | Render          | [Check Backend Status](https://multi-agent-ai-research-system-6u6z.onrender.com/health) |

**Live Application:**
[https://multi-agent-ai-research-system-delta.vercel.app/](https://multi-agent-ai-research-system-delta.vercel.app/)

Users can access the application, submit research topics or website URLs, execute the multi-agent workflow, and download generated reports.

---

## 📌 Overview

The **Multi-Agent AI Research System** is an intelligent AI-powered platform designed to automate the complete research process.

It uses multiple specialized AI agents to perform web research, content analysis, fact-checking, summarization, and professional report generation.

The system uses **LangGraph** to coordinate specialized AI agents, **OpenRouter** to access large language models, and **Tavily** to retrieve relevant information from the web.

Built with a React frontend and FastAPI backend, the platform allows users to enter a research topic or provide a website URL. The system processes the information through a coordinated workflow and generates structured research reports in downloadable PDF and Word formats.

---

## ✨ Key Features

- 🤖 **Multi-Agent Architecture:** Uses specialized AI agents to perform different research tasks.
- 🔎 **Automated Web Research:** Collects relevant information from the internet using Tavily.
- 🧠 **AI-Powered Analysis:** Analyzes collected information and identifies important findings.
- ✅ **Fact Verification:** Performs an additional fact-checking stage to review research findings.
- 📝 **Intelligent Summarization:** Generates clear and structured summaries.
- 🌐 **Website Research:** Crawls website content and processes information for research.
- 📄 **PDF Report Generation:** Creates downloadable PDF research reports.
- 📝 **Word Report Generation:** Generates editable Microsoft Word documents.
- 🗄️ **Research History:** Stores previous research records using SQLite.
- ⚡ **Real-Time Progress Updates:** Supports streaming research progress through Server-Sent Events (SSE).
- 📚 **Source Explorer:** Displays collected website pages, URLs, and extracted word counts.
- 🎨 **Modern User Interface:** Provides a React-based interface for interacting with the research system.
- ☁️ **Cloud Deployment:** Frontend and backend are deployed separately for online access.

---

## 🖥️ Application Screenshots

### 1. Main Dashboard



### 2. Research Workflow



### 3. Research Results



### 4. Generated Reports



### 5. Website Research



---

## ⚙️ How It Works

The system follows a sequential multi-agent workflow coordinated using LangGraph.

### 🤖 Five Specialized AI Agents

**1. Research Agent**

Collects relevant information and research sources using Tavily.

**2. Analysis Agent**

Processes the collected information, identifies important points, and organizes the findings.

**3. Fact-Checking Agent**

Reviews the collected information and checks the consistency of research findings.

**4. Summarization Agent**

Converts the analyzed information into a structured and readable summary.

**5. Report Generation Agent**

Generates professional research reports in PDF and Word formats.

### 🔄 Workflow Architecture

```mermaid
flowchart TD
    A[User Input] --> B[React Frontend]
    B --> C[FastAPI Backend]
    C --> D[LangGraph Workflow]
    D --> E[Research Agent]
    E --> F[Analysis Agent]
    F --> G[Fact-Checking Agent]
    G --> H[Summarization Agent]
    H --> I[Report Generation]
    I --> J[PDF Report]
    I --> K[Word Report]
    J --> L[SQLite Database]
    K --> L
    L --> M[Research History]
```

### Workflow Architecture - Text View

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

## 🌐 Website Research Workflow

The system also supports research based on website URLs.

The website research workflow follows these stages:

1. Accepts a website URL from the user.
2. Crawls and collects website content.
3. Processes the extracted content.
4. Analyzes the collected information.
5. Performs fact-checking.
6. Generates a structured summary.
7. Creates PDF and Word research reports.

### Website Source Explorer

The Source Explorer allows users to view the pages collected during website crawling, including:

- Page titles
- Source URLs
- Extracted word counts
- Total pages crawled
- Available research sources

This allows users to generate research reports based on website content without manually collecting information.

---

## 📄 Research Report Generation

The system automatically generates professional research documents after completing the multi-agent workflow.

### Supported Formats

**PDF Report**

- Structured research summary
- Organized sections
- Downloadable document

**Word Report**

- Editable DOCX document
- Structured research content
- Downloadable document

Users can also access previous research reports through Research History.

---

## 🛠️ Technology Stack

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
- BeautifulSoup

### Report Generation

- ReportLab (PDF)
- python-docx (Word)

### Database

- SQLite

### Development and Deployment Tools

- Visual Studio Code
- Git
- GitHub
- Swagger UI
- Vercel
- Render

---

## 📁 Project Structure

```text
Multi-Agent-AI-Research-System/
│
├── backend/
│   ├── agents/
│   │   ├── analysis_agent.py
│   │   ├── docx_report_agent.py
│   │   ├── fact_check_agent.py
│   │   ├── report_agent.py
│   │   ├── research_agent.py
│   │   └── summarization_agent.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   └── db.py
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
│
├── docs/
│   └── images/
│       ├── dashboard.png
│       ├── generated-reports.png
│       ├── research-results.png
│       ├── research-workflow.png
│       └── website_research_result.png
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
└── README.md
```

**Note:** Runtime-generated files such as database files, uploaded files, generated reports, environment variables, and virtual environments are excluded from Git tracking. The folder structure above illustrates the project layout; runtime folders and local files may be created when the application runs.

---

## 🚀 Installation and Setup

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
git clone https://github.com/sekar-rgb/Multi-Agent-AI-Research-System.git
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

- OpenRouter: [https://openrouter.ai/](https://openrouter.ai/)
- Tavily: [https://tavily.com/](https://tavily.com/)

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

## 🔌 API Endpoints

The FastAPI backend provides the following endpoints.

| Method | Endpoint                                        | Description                         |
| ------ | ----------------------------------------------- | ----------------------------------- |
| GET    | `/`                                             | Root endpoint                       |
| GET    | `/health`                                       | Health check                        |
| POST   | `/research`                                     | Start topic-based research          |
| POST   | `/research/stream`                              | Stream topic research progress      |
| POST   | `/website-research`                             | Start website-based research        |
| POST   | `/website-research/stream`                      | Stream website research progress    |
| GET    | `/research-history`                             | Retrieve research history           |
| GET    | `/research-history/{research_id}`               | Retrieve a specific research record |
| DELETE | `/research-history/{research_id}`               | Delete a research record            |
| GET    | `/research-history/{research_id}/download`      | Download PDF report                 |
| GET    | `/research-history/{research_id}/download-docx` | Download Word report                |
| GET    | `/download-report`                              | Download the latest PDF report      |
| GET    | `/download-docx`                                | Download the latest Word report     |

For request parameters and response details, refer to the interactive Swagger documentation:

[https://multi-agent-ai-research-system-6u6z.onrender.com/docs](https://multi-agent-ai-research-system-6u6z.onrender.com/docs)

---

## 🗄️ Database

The project uses SQLite to maintain research history.

The database stores research-related information, including:

- Research ID
- Research topic or website URL
- Research summary
- Research status
- Report file paths
- Research timestamps

The database is initialized by the backend application.

**Deployment Note:** The current Render Free deployment uses local SQLite and filesystem storage. Data stored on an ephemeral instance may not persist across restarts or redeployments. Persistent cloud storage or a managed database is a potential future improvement.

---

## ☁️ Deployment Architecture

The application is deployed using separate frontend and backend services.

```mermaid
flowchart TD
    A[User Browser] --> B[Vercel Frontend]
    B --> C[Render Backend]
    C --> D[FastAPI Application]
    D --> E[LangGraph Agents]
    E --> F[OpenRouter]
    E --> G[Tavily API]
    D --> H[SQLite Database]
    D --> I[PDF / DOCX Generation]
    I --> B
```

### Deployment Services

| Service          | Platform   |
| ---------------- | ---------- |
| Frontend Hosting | Vercel     |
| Backend Hosting  | Render     |
| API Framework    | FastAPI    |
| Database         | SQLite     |
| LLM Provider     | OpenRouter |
| Web Research     | Tavily     |

---

## 🔐 Configuration and Security

- Store API credentials in the root `.env` file.
- Do not commit API keys or passwords to GitHub.
- Keep `.env` excluded through `.gitignore`.
- Do not upload the Python virtual environment.
- Do not upload `node_modules`.
- Generated reports and uploaded files should be excluded from version control.
- Keep local database files out of the public repository.
- Configure backend CORS to allow only trusted frontend origins.

---

## 🔮 Future Improvements

Potential areas for future development include:

- Support for additional LLM providers.
- More advanced research evaluation and source verification.
- Improved agent coordination and workflow optimization.
- Additional document export formats.
- Enhanced research visualization.
- User authentication and access management.
- Persistent cloud database and file storage.
- Improved scalability and performance monitoring.

---

## 🎓 Learning Outcomes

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
- Website crawling and content extraction.
- Full-stack AI application development.
- Cloud application deployment using Vercel and Render.

---

## 👨‍💻 Author

**Developed by Sekar**

GitHub: [https://github.com/sekar-rgb](https://github.com/sekar-rgb)

Repository: [https://github.com/sekar-rgb/Multi-Agent-AI-Research-System](https://github.com/sekar-rgb/Multi-Agent-AI-Research-System)

---

\<p align="center">   \<strong>🤖 Multi-Agent AI Research System\</strong>   \<br>   Automating research through intelligent AI agents.   \<br>\<br>   \<a href="[https://multi-agent-ai-research-system-delta.vercel.app/](https://multi-agent-ai-research-system-delta.vercel.app/)">     🚀 Explore the Live Application   \</a> \</p>
