from typing import TypedDict, Callable, Optional
from pathlib import Path
import sys

from langgraph.graph import StateGraph, END

# =====================================================
# PROJECT PATH CONFIGURATION
# =====================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# =====================================================
# IMPORTS
# =====================================================

from backend.tools.website_crawler import WebsiteCrawler
from backend.agents.analysis_agent import AnalysisAgent
from backend.agents.fact_check_agent import FactCheckingAgent
from backend.agents.summarization_agent import SummarizationAgent
from backend.agents.report_agent import ReportGenerationAgent
from backend.agents.docx_report_agent import WordReportGenerationAgent


# =====================================================
# PROGRESS CALLBACK
# =====================================================

ProgressCallback = Optional[Callable[[dict], None]]


def send_progress(callback, agent, status, message, progress):

    if not callback:
        return

    try:
        callback({
            "type": "progress",
            "agent": agent,
            "status": status,
            "message": message,
            "progress": progress
        })

    except Exception as error:
        print("Progress callback error:", error)


# =====================================================
# WEBSITE RESEARCH STATE
# =====================================================

class WebsiteResearchState(TypedDict, total=False):

    website_url: str
    website_data: dict
    research_results: list
    sources: list
    total_pages: int
    total_words: int
    analysis: str
    fact_check_report: str
    summary: str
    report_path: str
    docx_path: str
    error: str


# =====================================================
# NODE 1: WEBSITE CRAWLING
# =====================================================

def website_crawl_node(state: WebsiteResearchState):

    print("\n[1/6] Website Crawling Started...")

    try:

        crawler = WebsiteCrawler(
            max_pages=10,
            max_depth=2,
            delay=0.5,
            timeout=15,
            max_words_per_page=1200
        )

        website_data = crawler.crawl(
            state["website_url"]
        )

        pages = website_data.get("pages", [])

        if not pages:
            raise ValueError(
                "No readable website content was extracted."
            )

        sources = []

        for page in pages:

            content = str(page.get("content", ""))

            word_count = page.get("word_count")

            if word_count is None:
                word_count = len(content.split())

            sources.append({
                "title": str(
                    page.get("title") or "Untitled Page"
                ),
                "url": str(
                    page.get("url") or ""
                ),
                "word_count": int(word_count)
            })

        total_words = website_data.get("total_words")

        if total_words is None:
            total_words = sum(
                source["word_count"]
                for source in sources
            )

        print(
            f"Website Crawling Completed: {len(pages)} pages"
        )

        return {
            "website_data": website_data,
            "research_results": pages,
            "sources": sources,
            "total_pages": len(pages),
            "total_words": total_words
        }

    except Exception as error:

        return {
            "error": f"Website crawling failed: {str(error)}"
        }


# =====================================================
# NODE 2: CONTENT PROCESSING
# =====================================================

def content_processing_node(state: WebsiteResearchState):

    print("\n[2/6] Processing Website Content...")

    try:

        pages = state.get("research_results", [])

        if not pages:
            raise ValueError("No website pages available.")

        processed_sources = []

        total_character_budget = 24000
        remaining_budget = total_character_budget

        for page in pages:

            if remaining_budget <= 0:
                break

            title = str(
                page.get("title", "Untitled Page")
            )

            url = str(
                page.get("url", "")
            )

            content = str(
                page.get("content", "")
            )

            if not content.strip():
                continue

            selected_content = content[:remaining_budget]

            processed_sources.append({
                "title": title,
                "url": url,
                "content": selected_content
            })

            remaining_budget -= len(selected_content)

        if not processed_sources:
            raise ValueError(
                "No usable website content found."
            )

        print(
            "Processed Sources:",
            len(processed_sources)
        )

        return {
            "research_results": processed_sources
        }

    except Exception as error:

        return {
            "error": f"Content processing failed: {str(error)}"
        }


# =====================================================
# NODE 3: WEBSITE ANALYSIS
# =====================================================

def website_analysis_node(state: WebsiteResearchState):

    print("\n[3/6] Website Analysis Started...")

    try:

        agent = AnalysisAgent()

        analysis = agent.analyze(
            state["research_results"]
        )

        if not analysis or "failed" in analysis.lower():
            raise ValueError(str(analysis))

        print("Website Analysis Completed.")

        return {
            "analysis": analysis
        }

    except Exception as error:

        return {
            "error": f"Website analysis failed: {str(error)}"
        }


# =====================================================
# NODE 4: FACT CHECKING
# =====================================================

def website_fact_check_node(state: WebsiteResearchState):

    print("\n[4/6] Website Fact Checking Started...")

    try:

        agent = FactCheckingAgent()

        fact_check_report = agent.fact_check(
            research_results=state["research_results"],
            analysis_text=state["analysis"]
        )

        if not fact_check_report:
            raise ValueError(
                "Fact checking returned empty output."
            )

        print("Website Fact Checking Completed.")

        return {
            "fact_check_report": fact_check_report
        }

    except Exception as error:

        return {
            "error": f"Website fact checking failed: {str(error)}"
        }


# =====================================================
# NODE 5: SUMMARIZATION
# =====================================================

def website_summarization_node(state: WebsiteResearchState):

    print("\n[5/6] Website Summarization Started...")

    try:

        agent = SummarizationAgent()

        summary = agent.summarize(
            analysis_text=state["analysis"],
            fact_check_report=state["fact_check_report"]
        )

        if not summary:
            raise ValueError(
                "Summarization returned empty output."
            )

        print("Website Summarization Completed.")

        return {
            "summary": summary
        }

    except Exception as error:

        return {
            "error": f"Website summarization failed: {str(error)}"
        }


# =====================================================
# NODE 6: PDF AND WORD REPORT GENERATION
# =====================================================

def website_report_node(state: WebsiteResearchState):

    print("\n[6/6] Generating Website Research Reports...")

    try:

        topic = f"Website Research - {state['website_url']}"

        pdf_agent = ReportGenerationAgent()

        report_path = pdf_agent.generate_report(
            topic=topic,
            research_results=state["research_results"],
            analysis=state["analysis"],
            fact_check_report=state["fact_check_report"],
            summary=state["summary"]
        )

        if not report_path:
            raise ValueError(
                "PDF generation returned an empty path."
            )

        print("Website PDF Generated:", report_path)

        word_agent = WordReportGenerationAgent()

        docx_path = word_agent.generate_report(
            topic=topic,
            research_results=state["research_results"],
            analysis=state["analysis"],
            fact_check_report=state["fact_check_report"],
            summary=state["summary"]
        )

        if not docx_path:
            raise ValueError(
                "Word generation returned an empty path."
            )

        print("Website Word Report Generated:", docx_path)

        return {
            "report_path": str(report_path),
            "docx_path": str(docx_path)
        }

    except Exception as error:

        return {
            "error": f"Website report generation failed: {str(error)}"
        }


# =====================================================
# ERROR ROUTING
# =====================================================

def check_website_error(state: WebsiteResearchState):

    if state.get("error"):
        print("\nWORKFLOW ERROR:", state["error"])
        return "error"

    return "continue"


# =====================================================
# BUILD WEBSITE WORKFLOW
# =====================================================

def build_website_workflow(progress_callback=None):

    workflow = StateGraph(WebsiteResearchState)

    nodes = [
        (
            "website_crawl",
            website_crawl_node,
            "Website Crawling",
            10
        ),
        (
            "content_processing",
            content_processing_node,
            "Content Processing",
            25
        ),
        (
            "analysis",
            website_analysis_node,
            "Analysis Agent",
            45
        ),
        (
            "fact_check",
            website_fact_check_node,
            "Fact Checking Agent",
            65
        ),
        (
            "summarization",
            website_summarization_node,
            "Summarization Agent",
            80
        ),
        (
            "report",
            website_report_node,
            "Report Generation",
            95
        )
    ]

    for node_name, node_function, label, progress in nodes:

        def create_node(
            function,
            name,
            description,
            percentage
        ):

            def execute(state):

                send_progress(
                    progress_callback,
                    name,
                    "processing",
                    f"{description} started",
                    percentage
                )

                result = function(state)

                if result.get("error"):

                    send_progress(
                        progress_callback,
                        name,
                        "failed",
                        result["error"],
                        percentage
                    )

                else:

                    send_progress(
                        progress_callback,
                        name,
                        "completed",
                        f"{description} completed",
                        percentage
                    )

                return result

            return execute

        workflow.add_node(
            node_name,
            create_node(
                node_function,
                node_name,
                label,
                progress
            )
        )

    workflow.set_entry_point("website_crawl")

    workflow.add_conditional_edges(
        "website_crawl",
        check_website_error,
        {
            "continue": "content_processing",
            "error": END
        }
    )

    workflow.add_conditional_edges(
        "content_processing",
        check_website_error,
        {
            "continue": "analysis",
            "error": END
        }
    )

    workflow.add_conditional_edges(
        "analysis",
        check_website_error,
        {
            "continue": "fact_check",
            "error": END
        }
    )

    workflow.add_conditional_edges(
        "fact_check",
        check_website_error,
        {
            "continue": "summarization",
            "error": END
        }
    )

    workflow.add_conditional_edges(
        "summarization",
        check_website_error,
        {
            "continue": "report",
            "error": END
        }
    )

    workflow.add_edge("report", END)

    return workflow.compile()


# =====================================================
# RUN WEBSITE RESEARCH WORKFLOW
# =====================================================

def run_website_research_workflow(
    website_url: str,
    progress_callback=None
):

    app = build_website_workflow(
        progress_callback=progress_callback
    )

    initial_state = {
        "website_url": website_url
    }

    result = app.invoke(initial_state)

    if result.get("error"):
        raise RuntimeError(result["error"])

    if not result.get("report_path"):
        raise RuntimeError(
            "Website research completed without generating a PDF."
        )

    if not result.get("docx_path"):
        raise RuntimeError(
            "Website research completed without generating a Word report."
        )

    send_progress(
        progress_callback,
        "workflow",
        "completed",
        "Website research completed successfully",
        100
    )

    return {
        "status": "success",
        "website": website_url,
        "source_count": result.get("total_pages", 0),
        "total_words": result.get("total_words", 0),
        "sources": result.get("sources", []),
        "summary": result.get("summary", ""),
        "report_path": result["report_path"],
        "docx_path": result["docx_path"]
    }


# =====================================================
# STANDALONE TEST
# =====================================================

if __name__ == "__main__":

    website_url = input(
        "Enter Website URL: "
    ).strip()

    def terminal_progress(data):
        print("PROGRESS:", data)

    try:

        result = run_website_research_workflow(
            website_url,
            progress_callback=terminal_progress
        )

        print("\n===================================")
        print(" WEBSITE RESEARCH COMPLETED")
        print("===================================")

        print("Website:", result["website"])
        print("Sources:", result["source_count"])
        print("Total Words:", result["total_words"])
        print("PDF Report:", result["report_path"])
        print("Word Report:", result["docx_path"])

        print("\nSummary Preview:")
        print(result["summary"][:1000])

    except Exception as error:

        print("\nWEBSITE WORKFLOW FAILED:")
        print(error)












