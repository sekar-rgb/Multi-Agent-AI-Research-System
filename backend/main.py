from pathlib import Path
from typing import Optional
from urllib.parse import urlparse
import re
import json
import queue
import threading

from fastapi import FastAPI, HTTPException, Request, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel, Field

from backend.workflow.graph import run_research_workflow
from backend.workflow.website_graph import run_website_research_workflow

from backend.database.db import (
    initialize_database,
    save_research,
    get_all_research,
    get_research_by_id,
    delete_research
)


# ==========================================
# CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]
REPORT_DIR = BASE_DIR / "generated_reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

LATEST_REPORT_PATH: Optional[Path] = None
LATEST_DOCX_PATH: Optional[Path] = None

DOCX_MEDIA_TYPE = (
    "application/vnd.openxmlformats-officedocument."
    "wordprocessingml.document"
)


app = FastAPI(
    title="Multi-Agent AI Research System",
    description="AI-powered multi-agent research and report generation API",
    version="2.3.0"
)


# ==========================================
# DATABASE STARTUP
# ==========================================

@app.on_event("startup")
def startup_event():

    initialize_database()

    print("SQLite Database Connected Successfully!")


# ==========================================
# CORS CONFIGURATION
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://multi-agent-ai-research-system-delta.vercel.app",
        "https://multi-agent-ai-research-system-efj3te30i-sekar-ai-projects.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ==========================================
# REQUEST MODELS
# ==========================================

class ResearchRequest(BaseModel):

    topic: str = Field(
        ...,
        min_length=3,
        max_length=500
    )


class WebsiteResearchRequest(BaseModel):

    website_url: str = Field(
        ...,
        min_length=8,
        max_length=2048
    )


# ==========================================
# SOURCE MODEL
# ==========================================

class WebsiteSource(BaseModel):

    title: str
    url: str
    word_count: int


# ==========================================
# RESPONSE MODELS
# ==========================================

class ResearchResponse(BaseModel):

    status: str
    research_id: int
    topic: str
    source_count: int
    summary: Optional[str] = None
    download_url: Optional[str] = None
    docx_download_url: Optional[str] = None


class WebsiteResearchResponse(BaseModel):

    status: str
    research_id: int
    website: str
    source_count: int
    total_words: int

    sources: list[WebsiteSource] = Field(
        default_factory=list
    )

    summary: Optional[str] = None
    download_url: Optional[str] = None
    docx_download_url: Optional[str] = None


# ==========================================
# ERROR CLASSIFICATION
# ==========================================

def classify_error(error: Exception):

    message = str(error).lower()

    if (
        "ratelimit" in message
        or "rate limit" in message
        or "429" in message
        or "quota exceeded" in message
    ):
        return 429

    if (
        "authenticationerror" in message
        or "authentication failed" in message
        or "invalid api key" in message
        or "unauthorized" in message
    ):
        return 502

    if (
        "timeouterror" in message
        or "timed out" in message
        or "timeout" in message
    ):
        return 504

    if (
        "servererror" in message
        or "502" in message
        or "503" in message
        or "upstream" in message
    ):
        return 502

    return 500


def create_error_response(error: Exception):

    status_code = classify_error(error)

    if status_code == 429:

        detail = (
            "AI model rate limit exceeded. "
            "Please wait for the quota reset or use another available model."
        )

    elif status_code == 502:

        detail = (
            "An upstream AI service error occurred. "
            "Please try again later."
        )

    elif status_code == 504:

        detail = (
            "The AI service request timed out. "
            "Please try again later."
        )

    else:

        detail = str(error)

    return HTTPException(
        status_code=status_code,
        detail=detail
    )


# ==========================================
# FILENAME VALIDATION
# ==========================================

def sanitize_filename(name: str, extension: str) -> str:

    name = name.strip()

    if name.lower().endswith(extension):
        name = name[:-len(extension)]

    name = re.sub(r'[^\w\s-]', '', name)
    name = re.sub(r'[\s-]+', '_', name)
    name = name.strip('_')

    if not name:

        raise HTTPException(
            status_code=400,
            detail="Please enter a valid filename."
        )

    return name[:100] + extension


def create_download_filename(name: str) -> str:

    return sanitize_filename(name, ".pdf")


def create_docx_download_filename(name: str) -> str:

    return sanitize_filename(name, ".docx")


# ==========================================
# REPORT PATH VALIDATION
# ==========================================

def validate_report_path(report_path):

    if not report_path:

        raise RuntimeError(
            "PDF report was not generated."
        )

    report_file = Path(report_path).resolve()

    if not report_file.is_relative_to(
        REPORT_DIR.resolve()
    ):

        raise RuntimeError(
            "Invalid PDF report location."
        )

    if not report_file.is_file():

        raise RuntimeError(
            "Generated PDF report was not found."
        )

    return report_file


def validate_docx_path(docx_path):

    if not docx_path:

        raise RuntimeError(
            "Word report was not generated."
        )

    docx_file = Path(docx_path).resolve()

    if not docx_file.is_relative_to(
        REPORT_DIR.resolve()
    ):

        raise RuntimeError(
            "Invalid Word report location."
        )

    if not docx_file.is_file():

        raise RuntimeError(
            "Generated Word report was not found."
        )

    if docx_file.suffix.lower() != ".docx":

        raise RuntimeError(
            "Invalid Word document format."
        )

    return docx_file


# ==========================================
# HOME
# ==========================================

@app.get("/")
def home():

    return {
        "message": "Multi-Agent AI Research System API",
        "status": "Running",
        "version": "2.3.0",
        "database": "SQLite",

        "available_modes": [
            "Topic Research",
            "Website Research"
        ],

        "endpoints": {
            "topic_research": "/research",
            "topic_research_stream": "/research/stream",

            "website_research": "/website-research",
            "website_research_stream": "/website-research/stream",

            "research_history": "/research-history",
            "research_history_details": "/research-history/{research_id}",
            "delete_history": "/research-history/{research_id}",

            "individual_pdf_download": "/research-history/{research_id}/download",
            "individual_docx_download": "/research-history/{research_id}/download-docx",

            "download_report": "/download-report",
            "download_docx": "/download-docx",

            "health": "/health",
            "documentation": "/docs"
        }
    }


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "AI Research Backend",
        "database": "SQLite"
    }


# ==========================================
# TOPIC RESEARCH PROCESSING
# ==========================================

def process_research(topic: str, progress_callback=None):

    global LATEST_REPORT_PATH
    global LATEST_DOCX_PATH

    result = run_research_workflow(
        topic=topic,
        progress_callback=progress_callback
    )

    if result.get("error"):
        raise RuntimeError(result["error"])

    report_file = validate_report_path(
        result.get("report_path")
    )

    docx_file = validate_docx_path(
        result.get("docx_path")
    )

    source_count = len(
        result.get("research_results", [])
    )

    summary = result.get("summary")

    research_id = save_research(
        research_type="topic",
        title=topic,
        source_count=source_count,
        total_words=0,
        summary=summary,
        sources=None,
        report_path=str(report_file),
        docx_path=str(docx_file)
    )

    LATEST_REPORT_PATH = report_file
    LATEST_DOCX_PATH = docx_file

    print("Topic Research Saved. ID:", research_id)
    print("PDF:", report_file)
    print("Word:", docx_file)

    return {
        "status": "success",
        "research_id": research_id,
        "topic": topic,
        "source_count": source_count,
        "summary": summary,
        "download_url": "/download-report",
        "docx_download_url": "/download-docx"
    }


# ==========================================
# WEBSITE RESEARCH PROCESSING
# ==========================================

def process_website_research(
    website_url: str,
    progress_callback=None
):

    global LATEST_REPORT_PATH
    global LATEST_DOCX_PATH

    website_url = website_url.strip()
    parsed_url = urlparse(website_url)

    if (
        parsed_url.scheme not in ("http", "https")
        or not parsed_url.netloc
        or not parsed_url.hostname
    ):

        raise HTTPException(
            status_code=400,
            detail="Please enter a valid HTTP or HTTPS website URL."
        )

    print("\n========== NEW WEBSITE RESEARCH REQUEST ==========")
    print("Website URL:", website_url)

    result = run_website_research_workflow(
        website_url=website_url,
        progress_callback=progress_callback
    )

    if result.get("error"):
        raise RuntimeError(result["error"])

    report_file = validate_report_path(
        result.get("report_path")
    )

    docx_file = validate_docx_path(
        result.get("docx_path")
    )

    sources = result.get("sources", [])

    source_count = result.get("source_count", 0)
    total_words = result.get("total_words", 0)
    summary = result.get("summary")

    print("\nWebsite Source Details:")

    for index, source in enumerate(sources, start=1):

        print(
            f"{index}. {source.get('title', 'Untitled Page')}"
        )

        print("URL:", source.get("url", ""))
        print("Words:", source.get("word_count", 0))

    research_id = save_research(
        research_type="website",
        title=result.get("website", website_url),
        website_url=result.get("website", website_url),
        source_count=source_count,
        total_words=total_words,
        summary=summary,
        sources=json.dumps(sources, ensure_ascii=False),
        report_path=str(report_file),
        docx_path=str(docx_file)
    )

    LATEST_REPORT_PATH = report_file
    LATEST_DOCX_PATH = docx_file

    print("Website Research Saved. ID:", research_id)
    print("PDF:", report_file)
    print("Word:", docx_file)

    return {
        "status": "success",
        "research_id": research_id,
        "website": result.get("website", website_url),
        "source_count": source_count,
        "total_words": total_words,
        "sources": sources,
        "summary": summary,
        "download_url": "/download-report",
        "docx_download_url": "/download-docx"
    }


# ==========================================
# TOPIC RESEARCH ENDPOINT
# ==========================================

@app.post(
    "/research",
    response_model=ResearchResponse
)
def start_research(
    request: ResearchRequest,
    http_request: Request
):

    print("\n========== NEW RESEARCH REQUEST ==========")
    print("Research Topic:", request.topic)

    try:

        result = process_research(request.topic)

        return ResearchResponse(
            status=result["status"],
            research_id=result["research_id"],
            topic=result["topic"],
            source_count=result["source_count"],
            summary=result["summary"],

            download_url=str(
                http_request.url_for("download_report")
            ),

            docx_download_url=str(
                http_request.url_for("download_docx")
            )
        )

    except HTTPException:
        raise

    except Exception as error:

        print("RESEARCH ERROR:", str(error))

        raise create_error_response(error)


# ==========================================
# WEBSITE RESEARCH ENDPOINT
# ==========================================

@app.post(
    "/website-research",
    response_model=WebsiteResearchResponse
)
def start_website_research(
    request: WebsiteResearchRequest,
    http_request: Request
):

    print("\n========== WEBSITE RESEARCH REQUEST ==========")
    print("Website:", request.website_url)

    try:

        result = process_website_research(
            request.website_url
        )

        return WebsiteResearchResponse(
            status=result["status"],
            research_id=result["research_id"],
            website=result["website"],
            source_count=result["source_count"],
            total_words=result["total_words"],
            sources=result["sources"],
            summary=result["summary"],

            download_url=str(
                http_request.url_for("download_report")
            ),

            docx_download_url=str(
                http_request.url_for("download_docx")
            )
        )

    except HTTPException:
        raise

    except Exception as error:

        print("WEBSITE RESEARCH ERROR:", str(error))

        raise create_error_response(error)


# ==========================================
# TOPIC RESEARCH STREAMING ENDPOINT
# ==========================================

@app.post("/research/stream")
def research_stream(request: ResearchRequest):

    print("\n========== STREAMING RESEARCH REQUEST ==========")
    print("Research Topic:", request.topic)

    event_queue = queue.Queue()

    def send_progress(progress):

        event_queue.put({
            "type": "progress",
            "data": progress
        })

    def research_worker():

        try:

            result = process_research(
                topic=request.topic,
                progress_callback=send_progress
            )

            event_queue.put({
                "type": "completed",
                "data": result
            })

        except Exception as error:

            print("STREAMING ERROR:", str(error))

            status_code = classify_error(error)

            if status_code == 429:

                message = (
                    "AI model rate limit exceeded. "
                    "Please wait for quota reset."
                )

            elif status_code == 504:

                message = (
                    "AI service request timed out."
                )

            elif status_code == 502:

                message = (
                    "AI service is temporarily unavailable."
                )

            else:

                message = str(error)

            event_queue.put({
                "type": "error",
                "data": {
                    "status_code": status_code,
                    "message": message
                }
            })

        finally:

            event_queue.put(None)

    def event_generator():

        worker = threading.Thread(
            target=research_worker,
            daemon=True
        )

        worker.start()

        while True:

            event = event_queue.get()

            if event is None:
                break

            yield (
                "data: "
                + json.dumps(event)
                + "\n\n"
            )

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


# ==========================================
# WEBSITE RESEARCH STREAMING ENDPOINT
# ==========================================

@app.post("/website-research/stream")
def website_research_stream(
    request: WebsiteResearchRequest
):

    print("\n========== STREAMING WEBSITE RESEARCH ==========")
    print("Website:", request.website_url)

    event_queue = queue.Queue()

    def send_progress(progress):

        event_queue.put({
            "type": "progress",
            "data": progress
        })

    def website_research_worker():

        try:

            result = process_website_research(
                website_url=request.website_url,
                progress_callback=send_progress
            )

            event_queue.put({
                "type": "completed",
                "data": result
            })

        except Exception as error:

            print(
                "WEBSITE STREAMING ERROR:",
                str(error)
            )

            status_code = classify_error(error)

            if status_code == 429:

                message = (
                    "AI model rate limit exceeded. "
                    "Please wait for quota reset."
                )

            elif status_code == 504:

                message = (
                    "AI service request timed out."
                )

            elif status_code == 502:

                message = (
                    "AI service is temporarily unavailable."
                )

            else:

                message = str(error)

            event_queue.put({
                "type": "error",
                "data": {
                    "status_code": status_code,
                    "message": message
                }
            })

        finally:

            event_queue.put(None)

    def event_generator():

        worker = threading.Thread(
            target=website_research_worker,
            daemon=True
        )

        worker.start()

        while True:

            event = event_queue.get()

            if event is None:
                break

            yield (
                "data: "
                + json.dumps(
                    event,
                    ensure_ascii=False
                )
                + "\n\n"
            )

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


# ==========================================
# GET ALL RESEARCH HISTORY
# ==========================================

@app.get("/research-history")
def research_history():

    try:

        records = get_all_research()

        return {
            "status": "success",
            "total_records": len(records),
            "history": records
        }

    except Exception as error:

        print("HISTORY ERROR:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve research history."
        )


# ==========================================
# GET RESEARCH BY ID
# ==========================================

@app.get("/research-history/{research_id}")
def research_history_details(research_id: int):

    try:

        record = get_research_by_id(research_id)

        if record is None:

            raise HTTPException(
                status_code=404,
                detail="Research history not found."
            )

        if record.get("sources"):

            try:

                record["sources"] = json.loads(
                    record["sources"]
                )

            except (json.JSONDecodeError, TypeError):

                record["sources"] = []

        else:

            record["sources"] = []

        return {
            "status": "success",
            "research": record
        }

    except HTTPException:
        raise

    except Exception as error:

        print("HISTORY DETAILS ERROR:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve research details."
        )


# ==========================================
# INDIVIDUAL RESEARCH PDF DOWNLOAD
# ==========================================

@app.get(
    "/research-history/{research_id}/download",
    name="download_history_report"
)
def download_history_report(research_id: int):

    try:

        record = get_research_by_id(research_id)

        if record is None:

            raise HTTPException(
                status_code=404,
                detail="Research history not found."
            )

        report_path = record.get("report_path")

        try:

            report_file = validate_report_path(
                report_path
            )

        except (RuntimeError, OSError, ValueError):

            raise HTTPException(
                status_code=404,
                detail="PDF report is unavailable for this research."
            )

        title = record.get("title") or f"Research_{research_id}"

        safe_filename = create_download_filename(title)

        print(
            f"Downloading research ID {research_id}: {safe_filename}"
        )

        return FileResponse(
            path=str(report_file),
            media_type="application/pdf",
            filename=safe_filename
        )

    except HTTPException:
        raise

    except Exception as error:

        print("INDIVIDUAL PDF DOWNLOAD ERROR:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to download this research report."
        )


# ==========================================
# INDIVIDUAL RESEARCH WORD DOWNLOAD
# ==========================================

@app.get(
    "/research-history/{research_id}/download-docx",
    name="download_history_docx"
)
def download_history_docx(research_id: int):

    try:

        record = get_research_by_id(research_id)

        if record is None:

            raise HTTPException(
                status_code=404,
                detail="Research history not found."
            )

        docx_path = record.get("docx_path")

        try:

            docx_file = validate_docx_path(
                docx_path
            )

        except (RuntimeError, OSError, ValueError):

            raise HTTPException(
                status_code=404,
                detail="Word report is unavailable for this research."
            )

        title = record.get("title") or f"Research_{research_id}"

        safe_filename = create_docx_download_filename(title)

        print(
            f"Downloading Word report for research ID {research_id}: "
            f"{safe_filename}"
        )

        return FileResponse(
            path=str(docx_file),
            media_type=DOCX_MEDIA_TYPE,
            filename=safe_filename
        )

    except HTTPException:
        raise

    except Exception as error:

        print("INDIVIDUAL WORD DOWNLOAD ERROR:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to download this research report."
        )


# ==========================================
# DELETE RESEARCH HISTORY
# ==========================================

@app.delete("/research-history/{research_id}")
def remove_research_history(research_id: int):

    try:

        deleted = delete_research(research_id)

        if not deleted:

            raise HTTPException(
                status_code=404,
                detail="Research history not found."
            )

        return {
            "status": "success",
            "message": "Research history deleted successfully.",
            "research_id": research_id
        }

    except HTTPException:
        raise

    except Exception as error:

        print("DELETE HISTORY ERROR:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to delete research history."
        )


# ==========================================
# LATEST PDF DOWNLOAD ENDPOINT
# ==========================================

@app.get(
    "/download-report",
    name="download_report"
)
def download_report(

    download_name: str = Query(
        ...,
        min_length=1,
        max_length=100,
        description="Enter your preferred PDF filename"
    )

):

    global LATEST_REPORT_PATH

    if LATEST_REPORT_PATH is None:

        raise HTTPException(
            status_code=404,
            detail="Please generate a research report first."
        )

    try:

        report_file = validate_report_path(
            LATEST_REPORT_PATH
        )

    except (RuntimeError, OSError, ValueError):

        raise HTTPException(
            status_code=404,
            detail="Generated PDF report not found."
        )

    safe_filename = create_download_filename(
        download_name
    )

    print("Downloading PDF as:", safe_filename)

    return FileResponse(
        path=str(report_file),
        media_type="application/pdf",
        filename=safe_filename
    )


# ==========================================
# LATEST WORD DOWNLOAD ENDPOINT
# ==========================================

@app.get(
    "/download-docx",
    name="download_docx"
)
def download_docx(

    download_name: str = Query(
        ...,
        min_length=1,
        max_length=100,
        description="Enter your preferred Word filename"
    )

):

    global LATEST_DOCX_PATH

    if LATEST_DOCX_PATH is None:

        raise HTTPException(
            status_code=404,
            detail="Please generate a Word report first."
        )

    try:

        docx_file = validate_docx_path(
            LATEST_DOCX_PATH
        )

    except (RuntimeError, OSError, ValueError):

        raise HTTPException(
            status_code=404,
            detail="Generated Word report not found."
        )

    safe_filename = create_docx_download_filename(
        download_name
    )

    print("Downloading Word as:", safe_filename)

    return FileResponse(
        path=str(docx_file),
        media_type=DOCX_MEDIA_TYPE,
        filename=safe_filename
    )