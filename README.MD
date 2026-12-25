# 🤖 Multi-Agent AI Research System

<p align="center">
  <strong>An intelligent AI-powered research automation platform built with LangGraph, FastAPI, React, OpenRouter, and Tavily.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" alt="FastAPI">
  <img src="https://img.shields.io/badge/React-19-61DAFB?logo=react" alt="React">
  <img src="https://img.shields.io/badge/LangGraph-Agent%20Workflow-purple" alt="LangGraph">
  <img src="https://img.shields.io/badge/OpenRouter-LLM-orange" alt="OpenRouter">
  <img src="https://img.shields.io/badge/Tavily-Web%20Research-green" alt="Tavily">
  <img src="https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite" alt="SQLite">
</p>

<p align="center">
  <a href="https://multi-agent-ai-research-system-delta.vercel.app/">
    <strong>🚀 Live Application</strong>
  </a>
  &nbsp; | &nbsp;
  <a href="https://multi-agent-ai-research-system-6u6z.onrender.com/docs">
    <strong>📚 API Documentation</strong>
  </a>
</p>

---

## 🚀 Live Deployment

The Multi-Agent AI Research System is deployed and accessible online.

| Component | Deployment | Link |
|---|---|---|
| Frontend | Vercel | [Open Application](https://multi-agent-ai-research-system-delta.vercel.app/) |
| Backend | Render | [Backend API](https://multi-agent-ai-research-system-6u6z.onrender.com) |
| API Documentation | FastAPI Swagger | [View API Docs](https://multi-agent-ai-research-system-6u6z.onrender.com/docs) |
| Health Check | Render | [Check Backend Status](https://multi-agent-ai-research-system-6u6z.onrender.com/health) |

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

![Main Dashboard](docs/images/dashboard.png)

### 2. Research Workflow

![Research Workflow](docs/images/research-workflow.png)

### 3. Research Results

![Research Results](docs/images/research-results.png)

### 4. Generated Reports

![Generated Reports](docs/images/generated-reports.png)

### 5. Website Research

![Website Research](docs/images/website_research_result.png)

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

Users can also access previous research reports through Research History and download previously generated reports.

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
- BeautifulSoup
- Python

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

- [OpenRouter](https://openrouter.ai/)
- [Tavily](https://tavily.com/)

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

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| POST | `/research` | Start topic-based research |
| POST | `/research/stream` | Stream topic research progress |
| POST | `/website-research` | Start website-based research |
| POST | `/website-research/stream` | Stream website research progress |
| GET | `/research-history` | Retrieve research history |
| GET | `/research-history/{research_id}` | Retrieve a specific research record |
| DELETE | `/research-history/{research_id}` | Delete a research record |
| GET | `/research-history/{research_id}/download` | Download PDF report |
| GET | `/research-history/{research_id}/download-docx` | Download Word report |
| GET | `/download-report` | Download the latest PDF report |
| GET | `/download-docx` | Download the latest Word report |

For request parameters and response details, refer to the interactive [Swagger API Documentation](https://multi-agent-ai-research-system-6u6z.onrender.com/docs).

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

| Service | Platform |
|---|---|
| Frontend Hosting | Vercel |
| Backend Hosting | Render |
| API Framework | FastAPI |
| Database | SQLite |
| LLM Provider | OpenRouter |
| Web Research | Tavily |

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

GitHub: [sekar-rgb](https://github.com/sekar-rgb)

Repository: [Multi-Agent-AI-Research-System](https://github.com/sekar-rgb/Multi-Agent-AI-Research-System)

---

<p align="center">
  <strong>🤖 Multi-Agent AI Research System</strong>
  <br>
  Automating research through intelligent AI agents.
  <br><br>
  <a href="https://multi-agent-ai-research-system-delta.vercel.app/">
    🚀 Explore the Live Application
  </a>
</p><div align="center">

# 🤖 Multi-Agent AI Research System

### An Intelligent Research Automation Platform Powered by AI Agents

Research smarter. Analyze deeper. Generate professional reports automatically.

<br>

[![Live Application](https://img.shields.io/badge/🚀_Live_Application-Visit_Project-00C7B7?style=for-the-badge)](https://multi-agent-ai-research-system-delta.vercel.app/)
[![API Documentation](https://img.shields.io/badge/API_Documentation-Swagger-85EA2D?style=for-the-badge&logo=swagger)](https://multi-agent-ai-research-system-6u6z.onrender.com/docs)

<br>

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=flat-square&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=black)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent_Workflow-7B61FF?style=flat-square)
![OpenRouter](https://img.shields.io/badge/OpenRouter-LLM-orange?style=flat-square)
![Tavily](https://img.shields.io/badge/Tavily-Web_Research-00A67E?style=flat-square)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Vercel](https://img.shields.io/badge/Frontend-Vercel-black?style=flat-square&logo=vercel)
![Render](https://img.shields.io/badge/Backend-Render-46E3B7?style=flat-square&logo=render)

<br><br>

### 🖥️ Application Preview

<a href="https://multi-agent-ai-research-system-delta.vercel.app/">
  <img src="docs/images/dashboard.png" alt="Multi-Agent AI Research System Dashboard" width="100%">
</a>

<br>

**[🚀 Explore the Live Application](https://multi-agent-ai-research-system-delta.vercel.app/)**

</div>

---

## 📌 Overview

The **Multi-Agent AI Research System** is an AI-powered research automation platform designed to simplify and automate the research process.

Instead of manually searching, analyzing, verifying, and organizing information, this platform uses five specialized AI agents to perform these tasks through a coordinated workflow.

Built using **LangGraph, FastAPI, React, OpenRouter, and Tavily**, the system can conduct topic-based research and website-based research, analyze collected information, perform fact-checking, generate summaries, and produce professional reports.

Users can download their research results in **PDF and Microsoft Word (DOCX)** formats.

### 🎯 Project Objective

To develop an intelligent multi-agent system that transforms research requests into structured, analyzed, and downloadable research reports with minimal manual effort.

---

## ✨ Key Features

<table>
<tr>
<td width="50%">

### 🤖 Multi-Agent AI Architecture
Five specialized AI agents collaborate through a coordinated LangGraph workflow.

</td>
<td width="50%">

### 🔎 Automated Web Research
Retrieves relevant research information and sources using Tavily.

</td>
</tr>
<tr>
<td width="50%">

### 🧠 Intelligent Analysis
Analyzes collected information and identifies important findings.

</td>
<td width="50%">

### ✅ Fact Checking
Includes a dedicated agent to review research findings and their consistency.

</td>
</tr>
<tr>
<td width="50%">

### 🌐 Website Research
Accepts website URLs, crawls pages, and extracts relevant content.

</td>
<td width="50%">

### ⚡ Real-Time Progress
Displays research workflow progress using Server-Sent Events (SSE).

</td>
</tr>
<tr>
<td width="50%">

### 📄 PDF Report Generation
Automatically creates downloadable PDF research documents.

</td>
<td width="50%">

### 📝 Word Report Generation
Generates editable Microsoft Word reports in DOCX format.

</td>
</tr>
<tr>
<td width="50%">

### 🗄️ Research History
Maintains previous research records using SQLite.

</td>
<td width="50%">

### 📚 Source Explorer
Displays collected website pages, source URLs, and extracted word counts.

</td>
</tr>
</table>

---

## 🖥️ Application Screenshots

Explore the major components of the application.

### 1. Main Dashboard

The central workspace for starting new research and accessing previous research activities.

![Main Dashboard](docs/images/dashboard.png)

### 2. Research Workflow

Displays the coordinated multi-agent research process.

![Research Workflow](docs/images/research-workflow.png)

### 3. Research Results

Displays the processed research findings and generated content.

![Research Results](docs/images/research-results.png)

### 4. Generated Reports

Provides access to downloadable PDF and Word research documents.

![Generated Reports](docs/images/generated-reports.png)

### 5. Website Research

Demonstrates website-based research and extracted source information.

![Website Research](docs/images/website_research_result.png)

---

## ⚙️ How It Works

The platform uses **LangGraph** to coordinate five specialized AI agents in a sequential workflow.

### 🤖 The Five AI Agents

| Agent | Responsibility |
|---|---|
| 1. Research Agent | Collects relevant information and research sources using Tavily. |
| 2. Analysis Agent | Analyzes collected information and identifies important findings. |
| 3. Fact-Checking Agent | Reviews research findings and checks their consistency. |
| 4. Summarization Agent | Converts analyzed information into structured summaries. |
| 5. Report Generation Agent | Generates professional PDF and Word reports. |

### 🔄 Multi-Agent Workflow Architecture

```mermaid
flowchart TD
    A["User Input"] --> B["React Frontend"]
    B --> C["FastAPI Backend"]
    C --> D["LangGraph Workflow"]

    D --> E["Research Agent"]
    E --> F["Analysis Agent"]
    F --> G["Fact-Checking Agent"]
    G --> H["Summarization Agent"]
    H --> I["Report Generation Agent"]

    I --> J["PDF Report"]
    I --> K["Word Report"]

    J --> L["Research History"]
    K --> L

    L --> M["SQLite Database"]
```

### 🔍 Workflow Explanation

1. User submits a research topic or website URL.
2. React frontend sends the request to the FastAPI backend.
3. LangGraph coordinates the research workflow.
4. Research Agent collects relevant information.
5. Analysis Agent processes the collected content.
6. Fact-Checking Agent reviews the findings.
7. Summarization Agent prepares structured research content.
8. Report Generation Agent creates PDF and DOCX documents.
9. Research information is stored in the SQLite database.
10. Users can access and download generated reports.

---

## 🌐 Website Research & Source Explorer

The platform also supports research using website URLs.

Users can provide a website address, allowing the system to collect and process website content.

### Website Research Process

```mermaid
flowchart TD
    A["Website URL"] --> B["Website Crawler"]
    B --> C["Page Collection"]
    C --> D["Content Extraction"]
    D --> E["Research Analysis"]
    E --> F["Fact Checking"]
    F --> G["Summarization"]
    G --> H["PDF / DOCX Reports"]
```

### 📚 Source Explorer

The Source Explorer provides information about collected website pages, including:

- Page titles
- Source URLs
- Extracted word counts
- Total pages crawled
- Available research sources

This feature helps users understand which website content was collected and used during research.

---

## 📄 Automated Report Generation

After completing the research workflow, the application generates downloadable research documents.

### PDF Report

- Structured research content
- Organized report sections
- Downloadable PDF document

### Word Report

- Editable DOCX document
- Structured research information
- Downloadable Microsoft Word file

### Research History

Users can also:

- View previous research records.
- Open previously completed research.
- Access historical research reports.
- Download previously generated PDF and DOCX documents.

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
| Git & GitHub | Version Control |

---

## 🏗️ Project Structure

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
├── requirements.txt
├── .gitignore
└── README.MD
```

*Note: Runtime-generated folders and files, including local databases, uploaded files, generated reports, environment variables, and virtual environments, may be created during application execution and are excluded from Git tracking.*

---

## 🚀 Installation & Setup

Follow these instructions to run the project locally.

### Prerequisites

Install the following tools:

- Python 3.11
- Node.js and npm
- Git
- OpenRouter API Key
- Tavily API Key

### 1. Clone the Repository

```bash
git clone https://github.com/sekar-rgb/Multi-Agent-AI-Research-System.git
```

```bash
cd Multi-Agent-AI-Research-System
```

### 2. Create a Python Virtual Environment

```bash
python -m venv venv
```

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory.

Add your API configuration:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=your_openrouter_model
TAVILY_API_KEY=your_tavily_api_key

APP_NAME=Multi-Agent AI Research System
DEBUG=False
```

Replace the placeholder values with your actual API credentials and model name.

API Services:

- [OpenRouter](https://openrouter.ai/)
- [Tavily](https://tavily.com/)

**Security:** Never upload your `.env` file or expose API credentials in a public repository.

### 5. Start the Backend Server

From the project root directory:

```bash
uvicorn backend.main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Install Frontend Dependencies

Open a new terminal:

```bash
cd frontend
```

Install the dependencies:

```bash
npm install
```

### 7. Start the Frontend

```bash
npm run dev
```

Open the development URL shown in the terminal, usually:

```text
http://localhost:5173
```

The backend and frontend should both be running to use the complete application.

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
| GET | `/download-report` | Download latest PDF report |
| GET | `/download-docx` | Download latest Word report |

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

**Deployment Note:** The current Render Free deployment uses local SQLite and filesystem storage. Data stored on an ephemeral instance may not persist across restarts or redeployments. Persistent cloud storage or a managed database is a potential future improvement.

---

## ☁️ Live Deployment Architecture

The application is deployed using separate frontend and backend services.

```mermaid
flowchart TD
    A["User"] --> B["Vercel Frontend"]
    B --> C["Render Backend"]
    C --> D["FastAPI Application"]

    D --> E["LangGraph Workflow"]
    E --> F["OpenRouter LLM"]
    E --> G["Tavily Search API"]

    D --> H["SQLite Database"]
    D --> I["PDF / DOCX Generation"]

    I --> B
```

### Deployment Links

| Component | Platform | Access |
|---|---|---|
| Frontend | Vercel | [Open Application](https://multi-agent-ai-research-system-delta.vercel.app/) |
| Backend | Render | [Backend API](https://multi-agent-ai-research-system-6u6z.onrender.com) |
| API Documentation | FastAPI Swagger | [View API Docs](https://multi-agent-ai-research-system-6u6z.onrender.com/docs) |
| Health Check | Render | [Check Backend](https://multi-agent-ai-research-system-6u6z.onrender.com/health) |

---

## 🔐 Security & Configuration

The project follows basic security practices:

- Store API credentials in the `.env` file.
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

AI/ML Developer | MCA Student | AI Enthusiast

[![GitHub](https://img.shields.io/badge/GitHub-sekar--rgb-181717?style=for-the-badge&logo=github)](https://github.com/sekar-rgb)

**Project Repository**

[Multi-Agent AI Research System](https://github.com/sekar-rgb/Multi-Agent-AI-Research-System)

</div>

---

<div align="center">

## 🤖 Multi-Agent AI Research System

**Automating research through intelligent AI agents.**

<br>

[![Explore Live Application](https://img.shields.io/badge/🚀_Explore_Live_Application-00C7B7?style=for-the-badge)](https://multi-agent-ai-research-system-delta.vercel.app/)

<br>

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

**Built with ❤️ by Sekar**

</div>