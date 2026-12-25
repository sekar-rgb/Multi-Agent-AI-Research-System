
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


# =====================================================
# ENVIRONMENT CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


class AnalysisAgent:

    def __init__(self):

        api_key = os.getenv("OPENROUTER_API_KEY")
        model = os.getenv("OPENROUTER_MODEL")

        if not api_key or not model:
            raise ValueError(
                "OPENROUTER_API_KEY or OPENROUTER_MODEL "
                "is missing in .env file."
            )

        self.llm = ChatOpenAI(
            model=model,
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",
            temperature=0.2,
            max_tokens=5000,
            timeout=180,

            # Avoid unnecessary retries on rate limits
            max_retries=0,

            extra_body={
                "reasoning": {
                    "effort": "none"
                }
            }
        )

        self.max_total_chars = 12000
        self.max_source_chars = 2500

    # =================================================
    # PREPARE RESEARCH SOURCES
    # =================================================

    def prepare_sources(self, research_results):

        if not research_results:
            raise ValueError(
                "No research sources provided for analysis."
            )

        prepared_sources = []
        seen_urls = set()
        remaining_budget = self.max_total_chars

        for result in research_results:

            if remaining_budget <= 0:
                break

            if not isinstance(result, dict):
                continue

            title = str(
                result.get("title", "Untitled Source")
            )

            url = str(
                result.get("url", "")
            )

            content = str(
                result.get("content", "")
            ).strip()

            if not content:
                continue

            if url and url in seen_urls:
                continue

            if url:
                seen_urls.add(url)

            content_limit = min(
                self.max_source_chars,
                remaining_budget
            )

            selected_content = content[:content_limit]

            if not selected_content:
                continue

            prepared_sources.append({
                "title": title,
                "url": url,
                "content": selected_content
            })

            remaining_budget -= len(selected_content)

        if not prepared_sources:
            raise ValueError(
                "No usable source content available."
            )

        return prepared_sources

    # =================================================
    # BUILD ANALYSIS PROMPT
    # =================================================

    def build_prompt(self, sources):

        source_sections = []

        for index, source in enumerate(
            sources,
            start=1
        ):

            source_text = f"""
SOURCE {index}

Title: {source['title']}
URL: {source['url']}

Content:
{source['content']}
"""

            source_sections.append(source_text)

        combined_sources = "\n\n".join(
            source_sections
        )

        prompt = f"""
You are an expert AI Research Analysis Agent.

Analyze the research sources and generate a structured,
accurate and professional research report.

IMPORTANT RULES:

1. Use only information from the provided sources.
2. Never invent facts, statistics, dates or references.
3. Distinguish evidence from interpretation.
4. Identify conflicting information.
5. Mention limitations where evidence is insufficient.
6. Include source numbers when discussing findings.
7. Write clear professional English.
8. Do not claim independent verification.
9. Do not introduce outside information.
10. Avoid unnecessary repetition.

RESEARCH SOURCES:

{combined_sources}

GENERATE THE ANALYSIS USING THIS STRUCTURE:

# Research Analysis

## 1. Introduction

Explain the research topic and background using
the available source information.

## 2. Source Overview

Briefly describe each source and its relevance.

## 3. Major Findings

Identify the most important findings supported
by the research sources.

## 4. Detailed Analysis

Explain relevant concepts, technologies,
methods, applications and developments.

## 5. Common Findings

Identify findings shared across multiple sources.

## 6. Conflicting Information

Explain differences between sources.
If none are found, mention that.

## 7. Trends and Observations

Describe important patterns explicitly supported
by the available sources.

## 8. Limitations

Explain missing, incomplete or insufficient evidence.

## 9. Conclusion

Provide a balanced conclusion based only
on the available research evidence.

OUTPUT REQUIREMENTS:

- Generate all nine sections.
- Use informative paragraphs.
- Use bullet points where appropriate.
- Include source numbers when relevant.
- Do not fabricate missing information.
- Do not include internal reasoning or planning.
- Return the final report directly.

Generate the complete research analysis.
"""

        return prompt

    # =================================================
    # EXTRACT RESPONSE CONTENT
    # =================================================

    def extract_content(self, response):

        content = response.content

        if isinstance(content, list):

            text_parts = []

            for item in content:

                if isinstance(item, dict):
                    text_parts.append(
                        str(item.get("text", ""))
                    )

                elif isinstance(item, str):
                    text_parts.append(item)

            content = "\n".join(text_parts)

        if not isinstance(content, str):
            content = str(content or "")

        return content.strip()

    # =================================================
    # CLASSIFY API ERRORS
    # =================================================

    def classify_error(self, error):

        status_code = getattr(
            error,
            "status_code",
            None
        )

        error_name = type(error).__name__
        error_message = str(error)

        if status_code == 429 or "RateLimit" in error_name:

            return (
                "Analysis failed: RateLimitError: "
                "OpenRouter API daily or request quota exceeded. "
                "Please wait for the quota reset or use an "
                "available model. No automatic retry was performed."
            )

        if status_code == 401 or status_code == 403:

            return (
                "Analysis failed: AuthenticationError: "
                "OpenRouter API authentication failed. "
                "Please check the API configuration."
            )

        if status_code == 408 or "Timeout" in error_name:

            return (
                "Analysis failed: TimeoutError: "
                "The AI analysis request timed out. "
                "Please try again later."
            )

        if status_code and status_code >= 500:

            return (
                "Analysis failed: ServerError: "
                "OpenRouter service is temporarily unavailable. "
                "Please try again later."
            )

        return (
            f"Analysis failed: {error_name}: {error_message}"
        )

    # =================================================
    # MAIN ANALYSIS FUNCTION
    # =================================================

    def analyze(self, research_results):

        try:

            print("\nPreparing Research Sources...")

            sources = self.prepare_sources(
                research_results
            )

            print(
                "Sources Selected:",
                len(sources)
            )

            total_chars = sum(
                len(source["content"])
                for source in sources
            )

            print(
                "Total Characters:",
                total_chars
            )

            print("\nStarting AI Research Analysis...")

            prompt = self.build_prompt(sources)

            response = self.llm.invoke(prompt)

            analysis = self.extract_content(response)

            metadata = getattr(
                response,
                "response_metadata",
                {}
            )

            finish_reason = metadata.get(
                "finish_reason",
                "unknown"
            )

            if not analysis:

                print("\nWARNING: Empty AI response.")

                raise ValueError(
                    "AI returned an empty analysis. "
                    f"Finish reason: {finish_reason}"
                )

            if len(analysis) < 100:

                print(
                    "\nWARNING: Analysis response is too short."
                )

                raise ValueError(
                    "AI returned an incomplete analysis."
                )

            if finish_reason == "length":

                print(
                    "\nWARNING: Analysis may have been "
                    "truncated because the token limit was reached."
                )

            print("\nResearch Analysis Completed!")

            print(
                "Analysis Characters:",
                len(analysis)
            )

            print(
                "Finish Reason:",
                finish_reason
            )

            return analysis

        except Exception as error:

            error_message = self.classify_error(error)

            print(
                "\nAnalysis Agent Error:",
                error_message
            )

            return error_message


# =====================================================
# TEST ANALYSIS AGENT
# =====================================================

if __name__ == "__main__":

    sample_sources = [

        {
            "title": "Artificial Intelligence",
            "url": "https://example.com/ai",
            "content": """
            Artificial Intelligence is a field of computer science
            focused on developing systems capable of performing
            tasks that normally require human intelligence.

            AI applications include machine learning,
            natural language processing, computer vision,
            and intelligent automation.
            """
        },

        {
            "title": "Machine Learning",
            "url": "https://example.com/ml",
            "content": """
            Machine Learning is a subset of Artificial Intelligence.
            It enables computer systems to learn patterns from data
            and improve their performance through experience.
            """
        }

    ]

    print(
        "\n========== ANALYSIS AGENT TEST ==========\n"
    )

    try:

        agent = AnalysisAgent()

        result = agent.analyze(sample_sources)

        print(
            "\n========== RESEARCH ANALYSIS ==========\n"
        )

        print(result)

        print(
            "\n========== TEST FINISHED ==========\n"
        )

    except Exception as error:

        print("\nTEST FAILED")

        print(
            type(error).__name__,
            str(error)
        )
