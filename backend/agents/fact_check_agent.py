import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


# =====================================================
# ENVIRONMENT CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


class FactCheckingAgent:

    def __init__(self):

        api_key = os.getenv("OPENROUTER_API_KEY")
        model = os.getenv("OPENROUTER_MODEL")

        if not api_key or not model:
            raise ValueError(
                "OPENROUTER_API_KEY or OPENROUTER_MODEL missing in .env file."
            )

        self.llm = ChatOpenAI(
            model=model,
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",
            temperature=0.1,
            max_tokens=4000,
            timeout=180,
            max_retries=2,

            # Disable reasoning where supported
            extra_body={
                "reasoning": {
                    "effort": "none"
                }
            }
        )

        self.max_source_chars = 900
        self.max_analysis_chars = 6000

    # =================================================
    # PREPARE SOURCES
    # =================================================

    def prepare_sources(self, research_results):

        print("\nPreparing Fact-Checking Sources...")

        prepared_sources = []

        for index, source in enumerate(
            research_results[:5],
            start=1
        ):

            if not isinstance(source, dict):
                continue

            title = source.get("title", "Untitled Source")
            url = source.get("url", "URL unavailable")
            content = source.get("content", "")

            if not content:
                continue

            content = str(content).strip()

            if not content:
                continue

            prepared_sources.append(
                f"""
SOURCE {index}

Title: {title}

URL: {url}

Content:
{content[:self.max_source_chars]}
"""
            )

        print(
            f"Sources Selected: {len(prepared_sources)}"
        )

        return "\n".join(prepared_sources)

    # =================================================
    # BUILD PROMPT
    # =================================================

    def build_prompt(self, analysis_text, sources_text):

        print("\nBuilding Fact-Checking Prompt...")

        return f"""
You are an AI Fact-Checking Agent.

Your task is to verify the claims in the research analysis
using the original research sources.

IMPORTANT RULES:

1. Use only the provided research sources.
2. Do not invent facts or information.
3. Identify important claims from the analysis.
4. Verify a maximum of 5 important claims.
5. Keep each explanation short and clear.
6. If evidence is insufficient, mark it as INSUFFICIENT EVIDENCE.
7. Clearly identify unsupported or conflicting claims.

Use these verification labels:

SUPPORTED
PARTIALLY SUPPORTED
UNSUPPORTED
CONFLICTING
INSUFFICIENT EVIDENCE

OUTPUT FORMAT:

FACT-CHECKING REPORT

1. CLAIM 1
Claim:
Verification:
Evidence:
Source:

2. CLAIM 2
Claim:
Verification:
Evidence:
Source:

3. CLAIM 3
Claim:
Verification:
Evidence:
Source:

OVERALL FACT-CHECKING RESULT:
- Supported Claims:
- Partially Supported Claims:
- Unsupported Claims:
- Conflicting Claims:
- Final Assessment:

RESEARCH ANALYSIS:

{analysis_text[:self.max_analysis_chars]}

ORIGINAL RESEARCH SOURCES:

{sources_text}

Now generate the fact-checking report.
"""

    # =================================================
    # FACT CHECK
    # =================================================

    def fact_check(self, analysis_text, research_results):

        try:

            if not analysis_text:
                return "Fact-checking failed: Analysis text is empty."

            if not research_results:
                return "Fact-checking failed: Research sources are empty."

            sources_text = self.prepare_sources(
                research_results
            )

            if not sources_text.strip():
                return "Fact-checking failed: No valid source content found."

            prompt = self.build_prompt(
                analysis_text,
                sources_text
            )

            print("\nStarting Fact-Checking...")
            print(
                "Comparing analysis with original sources...\n"
            )

            response = self.llm.invoke(prompt)

            result = response.content

            if isinstance(result, list):

                text_parts = []

                for item in result:

                    if isinstance(item, dict):
                        text_parts.append(
                            str(item.get("text", ""))
                        )

                    elif isinstance(item, str):
                        text_parts.append(item)

                result = "\n".join(text_parts)

            if not isinstance(result, str):
                result = str(result or "")

            result = result.strip()

            if not result:

                print("WARNING: Empty AI response.")

                metadata = getattr(
                    response,
                    "response_metadata",
                    {}
                )

                print(
                    "Response Metadata:",
                    metadata
                )

                finish_reason = metadata.get(
                    "finish_reason",
                    "unknown"
                )

                return (
                    "Fact-checking failed: Empty AI response. "
                    f"Finish reason: {finish_reason}"
                )

            print("\nFact-Checking Completed Successfully!")

            return result

        except Exception as error:

            print(
                "\nFACT-CHECKING ERROR:",
                type(error).__name__,
                str(error)
            )

            return (
                f"Fact-checking failed: "
                f"{type(error).__name__}: {error}"
            )


# =====================================================
# STANDALONE TEST
# =====================================================

if __name__ == "__main__":

    print(
        "\n========== FACT-CHECKING AGENT TEST ==========\n"
    )

    sample_sources = [

        {
            "title": "Introduction to Artificial Intelligence",
            "url": "https://example.com/ai",
            "content": (
                "Artificial Intelligence is a field of computer science "
                "that focuses on creating systems capable of performing "
                "tasks that normally require human intelligence. "
                "Applications include language processing, image "
                "recognition and decision support."
            )
        },

        {
            "title": "Introduction to Machine Learning",
            "url": "https://example.com/ml",
            "content": (
                "Machine Learning is a subset of Artificial Intelligence. "
                "It allows computer systems to learn patterns from data "
                "and improve their performance without being explicitly "
                "programmed for every task."
            )
        }

    ]

    sample_analysis = """
    Artificial Intelligence is a field of computer science
    that enables machines to perform tasks requiring human intelligence.

    Machine Learning is a subset of Artificial Intelligence
    that learns patterns from data.

    Every Machine Learning model always achieves 99% accuracy.

    Artificial Intelligence can completely replace all human workers.
    """

    agent = FactCheckingAgent()

    report = agent.fact_check(
        sample_analysis,
        sample_sources
    )

    print(
        "\n========== FACT-CHECKING REPORT ==========\n"
    )

    print(report)

    print(
        "\n========== TEST FINISHED ==========\n"
    )