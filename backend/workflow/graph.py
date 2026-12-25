
import sys
from pathlib import Path
from typing import TypedDict, List, Callable, Optional

from langgraph.graph import StateGraph, END

# Add backend directory to Python path
BASE_DIR = Path(__file__).resolve().parents[2]
BACKEND_DIR = BASE_DIR / "backend"

sys.path.insert(0, str(BACKEND_DIR))

from agents.research_agent import ResearchAgent
from agents.analysis_agent import AnalysisAgent
from agents.fact_check_agent import FactCheckingAgent
from agents.summarization_agent import SummarizationAgent
from agents.report_agent import ReportGenerationAgent
from agents.docx_report_agent import WordReportGenerationAgent


# Workflow State
class ResearchState(TypedDict, total=False):
    topic: str
    research_results: List[dict]
    analysis: str
    fact_check_report: str
    summary: str
    report_path: str
    docx_path: str
    error: str


# Agent names
AGENT_NAMES = {
    "research": "Research Agent",
    "analysis": "Analysis Agent",
    "fact_check": "Fact Checking Agent",
    "summarization": "Summarization Agent",
    "report": "Report Generation Agent",
}

AGENT_ORDER = [
    "research",
    "analysis",
    "fact_check",
    "summarization",
    "report",
]


# Agent 1: Research
def research_node(state: ResearchState):

    print("\n========== RESEARCH NODE ==========")

    try:
        agent = ResearchAgent()

        results = agent.research(
            topic=state["topic"],
            max_results=5
        )

        if not results:
            return {"error": "Research Agent returned no results."}

        print(f"\nResearch completed: {len(results)} sources found.")

        return {"research_results": results}

    except Exception as error:
        return {"error": f"Research failed: {error}"}


# Agent 2: Analysis
def analysis_node(state: ResearchState):

    print("\n========== ANALYSIS NODE ==========")

    try:
        agent = AnalysisAgent()

        analysis = agent.analyze(
            state["research_results"]
        )

        if not analysis or analysis.startswith("Analysis failed"):
            return {"error": analysis or "Analysis failed."}

        print("\nAnalysis completed.")

        return {"analysis": analysis}

    except Exception as error:
        return {"error": f"Analysis failed: {error}"}


# Agent 3: Fact Checking
def fact_check_node(state: ResearchState):

    print("\n========== FACT-CHECKING NODE ==========")

    try:
        agent = FactCheckingAgent()

        report = agent.fact_check(
            research_results=state["research_results"],
            analysis_text=state["analysis"]
        )

        if not report or report.startswith("Fact-checking failed"):
            return {"error": report or "Fact-checking failed."}

        print("\nFact-checking completed.")

        return {"fact_check_report": report}

    except Exception as error:
        return {"error": f"Fact-checking failed: {error}"}


# Agent 4: Summarization
def summarization_node(state: ResearchState):

    print("\n========== SUMMARIZATION NODE ==========")

    try:
        agent = SummarizationAgent()

        summary = agent.summarize(
            analysis_text=state["analysis"],
            fact_check_report=state["fact_check_report"]
        )

        if not summary or summary.startswith("Summarization failed"):
            return {"error": summary or "Summarization failed."}

        print("\nSummarization completed.")

        return {"summary": summary}

    except Exception as error:
        return {"error": f"Summarization failed: {error}"}


# Agent 5: PDF and Word Report Generation
def report_node(state: ResearchState):

    print("\n========== REPORT GENERATION NODE ==========")

    try:

        # Generate PDF report
        pdf_agent = ReportGenerationAgent()

        report_path = pdf_agent.generate_report(
            topic=state["topic"],
            research_results=state["research_results"],
            analysis=state["analysis"],
            fact_check_report=state["fact_check_report"],
            summary=state["summary"]
        )

        print("\nPDF report completed.")

        # Generate Word report using the same research data
        word_agent = WordReportGenerationAgent()

        docx_path = word_agent.generate_report(
            topic=state["topic"],
            research_results=state["research_results"],
            analysis=state["analysis"],
            fact_check_report=state["fact_check_report"],
            summary=state["summary"]
        )

        print("\nWord report completed.")

        return {
            "report_path": report_path,
            "docx_path": docx_path
        }

    except Exception as error:
        return {
            "error": f"Report generation failed: {error}"
        }


# Check workflow errors
def check_error(state: ResearchState):

    if state.get("error"):
        print("\nWORKFLOW STOPPED:", state["error"])
        return "stop"

    return "continue"


# Build LangGraph Workflow
def build_workflow():

    workflow = StateGraph(ResearchState)

    workflow.add_node("research", research_node)
    workflow.add_node("analysis", analysis_node)
    workflow.add_node("fact_check", fact_check_node)
    workflow.add_node("summarization", summarization_node)
    workflow.add_node("report", report_node)

    workflow.set_entry_point("research")

    workflow.add_conditional_edges(
        "research",
        check_error,
        {
            "continue": "analysis",
            "stop": END
        }
    )

    workflow.add_conditional_edges(
        "analysis",
        check_error,
        {
            "continue": "fact_check",
            "stop": END
        }
    )

    workflow.add_conditional_edges(
        "fact_check",
        check_error,
        {
            "continue": "summarization",
            "stop": END
        }
    )

    workflow.add_conditional_edges(
        "summarization",
        check_error,
        {
            "continue": "report",
            "stop": END
        }
    )

    workflow.add_edge("report", END)

    return workflow.compile()


# Run Complete Research Workflow with Progress Updates
def run_research_workflow(
    topic,
    progress_callback: Optional[Callable] = None
):

    app = build_workflow()

    initial_state = {
        "topic": topic
    }

    result = initial_state.copy()

    print("\n======================================")
    print(" MULTI-AGENT AI RESEARCH SYSTEM")
    print("======================================")

    if progress_callback:
        progress_callback({
            "current_agent": "research",
            "status": "processing",
            "completed_agents": [],
            "message": "Research started."
        })

    # Stream each completed agent update
    for event in app.stream(
        initial_state,
        stream_mode="updates"
    ):

        for node_name, node_output in event.items():

            result.update(node_output)

            if node_name not in AGENT_NAMES:
                continue

            if result.get("error"):

                if progress_callback:
                    progress_callback({
                        "current_agent": node_name,
                        "status": "failed",
                        "completed_agents": [
                            name for name in AGENT_ORDER
                            if name in result.get("_completed_agents", [])
                        ],
                        "error": result["error"]
                    })

                break

            completed_agents = result.get("_completed_agents", [])
            completed_agents.append(node_name)
            result["_completed_agents"] = completed_agents

            current_index = AGENT_ORDER.index(node_name)

            next_agent = (
                AGENT_ORDER[current_index + 1]
                if current_index + 1 < len(AGENT_ORDER)
                else None
            )

            print(f"\n{AGENT_NAMES[node_name]}: COMPLETED")

            if progress_callback:

                progress_callback({
                    "completed_agent": node_name,
                    "completed_agents": completed_agents.copy(),
                    "current_agent": next_agent,
                    "status": "completed",
                    "message": f"{AGENT_NAMES[node_name]} completed."
                })

                if next_agent:
                    progress_callback({
                        "current_agent": next_agent,
                        "status": "processing",
                        "completed_agents": completed_agents.copy(),
                        "message": f"{AGENT_NAMES[next_agent]} started."
                    })

            if result.get("error"):
                break

        if result.get("error"):
            break

    print("\n======================================")
    print(" WORKFLOW EXECUTION COMPLETED")
    print("======================================")

    if result.get("error"):

        print("\nError:", result["error"])

    elif result.get("report_path"):

        print("\nResearch Topic:", topic)
        print("PDF Report:", result["report_path"])
        print("Word Report:", result.get("docx_path"))

    if progress_callback and not result.get("error"):

        progress_callback({
            "current_agent": None,
            "status": "completed",
            "completed_agents": AGENT_ORDER.copy(),
            "message": "All agents completed successfully."
        })

    return result


# Main Test
if __name__ == "__main__":

    result = run_research_workflow(
        topic="Latest developments in Generative AI in 2026"
    )
