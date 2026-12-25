<div align="center">

# 🤖 Multi-Agent AI Research System

### An Intelligent Multi-Agent Research Automation Platform

Research smarter. Analyze deeper. Generate professional reports automatically.

<p>
  <strong>Built with LangGraph · FastAPI · React · OpenRouter · Tavily</strong>
</p>

<br>

[![Live Application](https://img.shields.io/badge/🚀_Live_Application-Visit_Project-00C7B7?style=for-the-badge)](https://multi-agent-ai-research-system-delta.vercel.app/)
[![API Documentation](https://img.shields.io/badge/API_Documentation-Swagger-85EA2D?style=for-the-badge&logo=swagger)](https://multi-agent-ai-research-system-6u6z.onrender.com/docs)
[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)](https://github.com/sekar-rgb/Multi-Agent-AI-Research-System)

<br>

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=flat-square&logo=fastapi)
![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react)
![Vite](https://img.shields.io/badge/Vite-8-646CFF?style=flat-square&logo=vite)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent_Workflow-7B61FF?style=flat-square)
![OpenRouter](https://img.shields.io/badge/OpenRouter-LLM-orange?style=flat-square)
![Tavily](https://img.shields.io/badge/Tavily-Web_Research-00A67E?style=flat-square)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=flat-square&logo=sqlite)
![Vercel](https://img.shields.io/badge/Frontend-Vercel-black?style=flat-square&logo=vercel)
![Render](https://img.shields.io/badge/Backend-Render-46E3B7?style=flat-square)

<br>

**🚀 [Explore the Live Application](https://multi-agent-ai-research-system-delta.vercel.app/)**

</div>

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Project Objective](#-project-objective)
- [Key Features](#-key-features)
- [Live Deployment](#-live-deployment)
- [Application Screenshots](#️-application-screenshots)
- [System Architecture](#️-system-architecture)
- [How It Works](#-how-it-works)
- [Website Research](#-website-research--source-explorer)
- [Report Generation](#-report-generation)
- [Technology Stack](#️-technology-stack)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [API Endpoints](#-api-endpoints)
- [Database](#️-database)
- [Deployment Architecture](#️-deployment-architecture)
- [Security](#-security)
- [Future Improvements](#-future-improvements)
- [Learning Outcomes](#-learning-outcomes)
- [Author](#-author)

---

## 🚀 Overview

The **Multi-Agent AI Research System** is an AI-powered research automation platform designed to simplify and automate the research process.

Traditional research often requires manually searching for information, collecting sources, analyzing content, verifying findings, preparing summaries, and creating reports.

This project addresses that process using **five specialized AI agents** coordinated through **LangGraph**.

Users can perform two types of research:

1. **Topic-Based Research:** Enter a research topic and collect relevant information from the web.
2. **Website-Based Research:** Provide a website URL and analyze its extracted content.

The system processes the collected information through multiple AI stages and generates structured research reports that users can download in PDF and Microsoft Word formats.

The application includes a modern React interface, a FastAPI backend, real-time workflow progress, research history, and a source explorer.

---

## 🎯 Project Objective

To develop an intelligent multi-agent AI system that transforms research topics and website URLs into structured, analyzed, and downloadable research reports with minimal manual effort.

The project demonstrates how multiple specialized AI agents can work together to automate a complete research workflow.

---

## ✨ Key Features

<table>
<tr>
<td width="50%">

### 🤖 Multi-Agent Architecture
Five specialized AI agents collaborate through a LangGraph workflow.

</td>
<td width="50%">

### 🔎 Automated Web Research
Retrieves relevant information and research sources using Tavily.

</td>
</tr>
<tr>
<td>

### 🧠 AI-Powered Analysis
Processes collected information and identifies important findings.

</td>
<td>

### ✅ Fact Checking
Includes a dedicated stage to review research findings and their consistency.

</td>
</tr>
<tr>
<td>

### 🌐 Website Research
Accepts website URLs, crawls pages, and extracts relevant content.

</td>
<td>

### ⚡ Real-Time Progress
Streams research workflow updates using Server-Sent Events (SSE).

</td>
</tr>
<tr>
<td>

### 📄 PDF Report Generation
Creates downloadable research reports in PDF format.

</td>
<td>

### 📝 Word Report Generation
Generates editable Microsoft Word documents in DOCX format.

</td>
</tr>
<tr>
<td>

### 🗄️ Research History
Stores and retrieves previous research records using SQLite.

</td>
<td>

### 📚 Source Explorer
Displays collected website pages, source URLs, and extracted word counts.

</td>
</tr>
<tr>
<td>

### 📥 Historical Downloads
Allows users to access and download previously generated reports.

</td>
<td>

### 🎨 Modern Interface
Provides a React-based research workspace with an organized user experience.

</td>
</tr>
</table>

---

## 🌍 Live Deployment

The application is deployed using separate frontend and backend services.

| Component | Platform | Access |
|---|---|---|
| Frontend | Vercel | [Open Application](https://multi-agent-ai-research-system-delta.vercel.app/) |
| Backend | Render | [Backend API](https://multi-agent-ai-research-system-6u6z.onrender.com) |
| API Documentation | FastAPI Swagger | [View API Docs](https://multi-agent-ai-research-system-6u6z.onrender.com/docs) |
| Health Check | Render | [Check Backend Status](https://multi-agent-ai-research-system-6u6z.onrender.com/health) |

**Deployment note:** The backend currently uses the Render Free service. After inactivity, the service may sleep and the first request can take additional time while it starts.

---

## 🖥️ Application Screenshots

The following screenshots demonstrate the major components of the application.

### 1. Main Dashboard

The central workspace for starting new research and accessing previous research activities.

![Main Dashboard](docs/images/dashboard.png)

### 2. Research Workflow

Displays the coordinated multi-agent research process.

![Research Workflow](docs/images/research-workflow.png)

### 3. Research Results

Displays processed research findings and generated content.

![Research Results](docs/images/research-results.png)

### 4. Generated Reports

Provides access to downloadable PDF and Word research documents.

![Generated Reports](docs/images/generated-reports.png)

### 5. Website Research

Demonstrates website-based research and extracted source information.

![Website Research](docs/images/website_research_result.png)

---

## 🏗️ System Architecture

The application follows a frontend-backend architecture with LangGraph coordinating the AI research workflow.

```mermaid
flowchart TD
    A["User"] --> B["React Frontend"]
    B --> C["FastAPI Backend"]
    C --> D["LangGraph Workflow"]

    D --> E["Research Agent"]
    E --> F["Analysis Agent"]
    F --> G["Fact-Checking Agent"]
    G --> H["Summarization Agent"]
    H --> I["Report Generation"]

    I --> J["PDF Report"]
    I --> K["Word Report"]

    C --> L["SQLite Database"]
    L --> M["Research History"]

    D --> N["OpenRouter"]
    E --> O["Tavily Search"]
```

### Architecture Components

| Component | Responsibility |
|---|---|
| React Frontend | Provides the user interface |
| FastAPI Backend | Handles API requests and application logic |
| LangGraph | Coordinates the multi-agent workflow |
| OpenRouter | Provides access to large language models |
| Tavily | Retrieves web research information |
| Website Crawler | Collects and extracts website content |
| SQLite | Stores research history |
| ReportLab | Generates PDF documents |
| python-docx | Generates Word documents |

---

## ⚙️ How It Works

The platform uses five specialized AI agents coordinated through a sequential LangGraph workflow.

### 🤖 The Five AI Agents

#### 1. Research Agent

- Collects relevant information for the requested topic.
- Retrieves web research sources using Tavily.
- Prepares research content for further processing.

#### 2. Analysis Agent

- Processes the collected information.
- Identifies important findings and key points.
- Organizes the research content.

#### 3. Fact-Checking Agent

- Reviews the collected research findings.
- Checks consistency across the available information.
- Helps identify questionable or unsupported statements.

#### 4. Summarization Agent

- Converts analyzed information into structured summaries.
- Organizes the findings into readable sections.
- Prepares content for report generation.

#### 5. Report Generation Agent

- Generates structured research reports.
- Creates downloadable PDF documents.
- Creates editable Word documents.

### 🔄 Multi-Agent Workflow

```mermaid
flowchart TD
    A["User Research Request"]
    B["Research Agent"]
    C["Analysis Agent"]
    D["Fact-Checking Agent"]
    E["Summarization Agent"]
    F["Report Generation Agent"]
    G["PDF Report"]
    H["DOCX Report"]
    I["Research History"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    F --> H
    G --> I
    H --> I
```

### Workflow Explanation

1. The user submits a research topic or website URL.
2. The React frontend sends the request to FastAPI.
3. LangGraph coordinates the research workflow.
4. The Research Agent collects relevant information.
5. The Analysis Agent processes the collected content.
6. The Fact-Checking Agent reviews the findings.
7. The Summarization Agent prepares structured content.
8. The Report Generation Agent creates PDF and DOCX documents.
9. Research information is stored in SQLite.
10. Users can access and download generated reports.

---

## 🌐 Website Research & Source Explorer

In addition to topic-based research, the platform supports research using website URLs.

Users can provide a website address, allowing the system to collect and process available website content.

### Website Research Process

```mermaid
flowchart TD
    A["Website URL"]
    B["Website Crawler"]
    C["Page Collection"]
    D["Content Extraction"]
    E["Research Analysis"]
    F["Fact Checking"]
    G["Summarization"]
    H["PDF / DOCX Reports"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
```

### 📚 Source Explorer

The Source Explorer provides information about collected website pages, including:

- Page titles
- Source URLs
- Extracted word counts
- Total pages crawled
- Available research sources

This feature helps users understand which website content was collected during the research process.

---

## 📄 Report Generation

After completing the multi-agent workflow, the application generates downloadable research documents.

### PDF Reports

Generated using ReportLab.

- Structured research content
- Organized report sections
- Downloadable PDF documents

### Word Reports

Generated using python-docx.

- Editable DOCX documents
- Structured research information
- Downloadable Microsoft Word files

### Research History

Users can:

- View previous research records.
- Open previously completed research.
- Access historical research reports.
- Download previously generated PDF documents.
- Download previously generated Word documents.
- Delete research history records.

---

## 🛠️ Technology Stack

### Frontend

| Technology | Purpose |
|---|---|
| React 19 | User Interface |
| JavaScript | Application Logic |
| Vite 8 | Frontend Development |
| HTML5 | Page Structure |
| CSS3 | Styling |

### Backend

| Technology | Purpose |
|---|---|
| Python 3.11 | Backend Programming |
| FastAPI | REST API Development |
| Uvicorn | ASGI Server |
| Pydantic | Data Validation |

### AI & Agent Framework

| Technology | Purpose |
|---|---|
| LangGraph | Multi-Agent Workflow Orchestration |
| LangChain | LLM Integration |
| OpenRouter | Large Language Model Access |

### Research & Data Processing

| Technology | Purpose |
|---|---|
| Tavily Search API | Web Research |
| BeautifulSoup | Website Content Extraction |
| Python | Data Processing |

### Report Generation

| Technology | Purpose |
|---|---|
| ReportLab | PDF Generation |
| python-docx | Word Document Generation |

### Database & Deployment

| Technology | Purpose |
|---|---|
| SQLite | Research History Storage |
| Vercel | Frontend Hosting |
| Render | Backend Hosting |
| Git | Version Control |
| GitHub | Source Code Hosting |

---

## 📁 Project Structure

The repository is organized into separate backend, frontend, and documentation directories.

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
│   └── main.py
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
├── .gitignore
├── README.MD
├── requirements.txt
└── test_openrouter.py
```

**Note:** The tree shows the main project files. Runtime-generated folders and files, such as local databases, uploaded files, generated reports, environment variables, and virtual environments, may be created during application execution and are not necessarily tracked in Git.

---

## 🚀 Installation and Setup

Follow these instructions to run the project locally.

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

From the project root directory:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root project directory.

Add your API configuration:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=your_openrouter_model
TAVILY_API_KEY=your_tavily_api_key

APP_NAME=Multi-Agent AI Research System
DEBUG=False
```

Replace the placeholder values with your actual API credentials and model name.

API services:

- [OpenRouter](https://openrouter.ai/)
- [Tavily](https://tavily.com/)

**Security:** Never upload your `.env` file or expose API credentials in a public repository.

### 5. Start the Backend Server

From the project root directory:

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

Open the development URL displayed in the terminal, usually:

```text
http://localhost:5173
```

The frontend and backend should both be running to use the complete application.

---

## 🔌 API Endpoints

The FastAPI backend provides the following endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Backend health check |
| POST | `/research` | Start topic-based research |
| POST | `/research/stream` | Stream topic research progress |
| POST | `/website-research` | Start website-based research |
| POST | `/website-research/stream` | Stream website research progress |
| GET | `/research-history` | Retrieve research history |
| GET | `/research-history/{research_id}` | Retrieve a specific research record |
| DELETE | `/research-history/{research_id}` | Delete a research record |
| GET | `/research-history/{research_id}/download` | Download historical PDF |
| GET | `/research-history/{research_id}/download-docx` | Download historical Word report |
| GET | `/download-report` | Download the latest PDF report |
| GET | `/download-docx` | Download the latest Word report |

For complete API details, request schemas, and response information, visit:

**[📚 Interactive API Documentation](https://multi-agent-ai-research-system-6u6z.onrender.com/docs)**

---

## 🗄️ Database

The project uses **SQLite** to maintain research history.

Research-related information includes:

- Research ID
- Research topic or website URL
- Research summary
- Research status
- Report file paths
- Research timestamps

The database is initialized by the backend application.

**Deployment limitation:** The current Render Free deployment uses local SQLite and filesystem storage. Data stored on an ephemeral instance may not persist across restarts or redeployments. Persistent cloud storage or a managed database is a potential future improvement.

---

## ☁️ Deployment Architecture

The application is deployed using separate frontend and backend services.

```mermaid
flowchart TD
    A["User Browser"]
    B["Vercel Frontend"]
    C["Render Backend"]
    D["FastAPI Application"]
    E["LangGraph Workflow"]
    F["OpenRouter"]
    G["Tavily API"]
    H["SQLite Database"]
    I["PDF / DOCX Generation"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    E --> G
    D --> H
    D --> I
    I --> B
```

### Deployment Services

| Component | Platform | Access |
|---|---|---|
| Frontend | Vercel | [Open Application](https://multi-agent-ai-research-system-delta.vercel.app/) |
| Backend | Render | [Backend API](https://multi-agent-ai-research-system-6u6z.onrender.com) |
| API Documentation | FastAPI Swagger | [View API Docs](https://multi-agent-ai-research-system-6u6z.onrender.com/docs) |
| Health Check | Render | [Check Backend](https://multi-agent-ai-research-system-6u6z.onrender.com/health) |

---

## 🔐 Security & Configuration

The project follows basic security practices:

- Store API credentials in the root `.env` file.
- Never commit API keys or passwords to GitHub.
- Keep `.env` excluded through `.gitignore`.
- Do not upload Python virtual environments.
- Do not upload `node_modules`.
- Exclude generated reports and uploaded files from version control.
- Keep local database files out of the public repository.
- Configure backend CORS to allow trusted frontend origins.

---

## 🔮 Future Improvements

Potential improvements planned for future versions:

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

- Multi-Agent AI Systems
- LangGraph Workflow Orchestration
- Large Language Model Integration
- Automated Web Research
- AI-Powered Content Analysis
- Fact-Checking Workflows
- Intelligent Summarization
- REST API Development using FastAPI
- Frontend Development using React
- PDF and Word Document Generation
- SQLite Database Integration
- Website Crawling and Content Extraction
- Full-Stack AI Application Development
- Cloud Deployment using Vercel and Render

---

## 👨‍💻 Author

<div align="center">

### Sekar

**AI/ML Developer | MCA Student | AI Enthusiast**

[![GitHub](https://img.shields.io/badge/GitHub-sekar--rgb-181717?style=for-the-badge&logo=github)](https://github.com/sekar-rgb)

**Project Repository**

[Multi-Agent AI Research System](https://github.com/sekar-rgb/Multi-Agent-AI-Research-System)

<br>

**🤖 Multi-Agent AI Research System**

*Automating research through intelligent AI agents.*

<br>

[![Explore Live Application](https://img.shields.io/badge/🚀_Explore_Live_Application-00C7B7?style=for-the-badge)](https://multi-agent-ai-research-system-delta.vercel.app/)

<br>

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

**Built with ❤️ by Sekar**

</div>