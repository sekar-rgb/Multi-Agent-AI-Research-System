import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


# --------------------------------------------------
# LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


class SummarizationAgent:

    def __init__(self):

        api_key = os.getenv("OPENROUTER_API_KEY")
        model = os.getenv("OPENROUTER_MODEL")

        if not api_key or not model:
            raise ValueError(
                "OpenRouter configuration is missing!"
            )

        self.llm = ChatOpenAI(
            model=model,
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",

            temperature=0.2,

            # Increased output token limit
            max_tokens=5000,

            timeout=180,
            max_retries=2,

            # Disable reasoning tokens where supported
            extra_body={
                "reasoning": {
                    "effort": "none"
                }
            }
        )

        self.max_analysis_chars = 6000
        self.max_fact_check_chars = 4000

    # --------------------------------------------------
    # BUILD SUMMARY PROMPT
    # --------------------------------------------------

    def build_prompt(self, analysis_text, fact_check_report):

        print("\nBuilding Research Summary Prompt...")

        return f"""
You are an expert AI Research Summarization Agent.

Create an accurate, structured and professional
research summary using ONLY the provided information.

RESEARCH ANALYSIS:

{analysis_text[:self.max_analysis_chars]}

FACT-CHECKING REPORT:

{fact_check_report[:self.max_fact_check_chars]}

YOUR TASKS:

1. Explain the main research topic.
2. Summarize the most important findings.
3. Highlight technology trends mentioned in the analysis.
4. Include findings supported by the available information.
5. Identify uncertain or unsupported claims.
6. Explain conflicting information, if any.
7. Describe important research limitations.
8. Provide a meaningful conclusion.

IMPORTANT RULES:

- Never invent facts, statistics or references.
- Do not present unsupported claims as verified facts.
- Use clear and professional English.
- Preserve important distinctions between sources.
- Avoid repeating the same information.
- Use the fact-checking report to identify unsupported claims.
- If information is unavailable, explicitly mention it.
- Do not introduce outside information.
- Make every section informative but concise.

OUTPUT FORMAT:

# RESEARCH SUMMARY

## 1. Research Overview

## 2. Key Findings

## 3. Important Technology Trends

## 4. Uncertain or Unsupported Information

## 5. Conflicting Information

## 6. Research Limitations

## 7. Final Conclusion

Generate the complete structured research summary.
"""

    # --------------------------------------------------
    # SUMMARIZE
    # --------------------------------------------------

    def summarize(self, analysis_text, fact_check_report):

        if not analysis_text:
            return "Summarization failed: No research analysis available."

        if not fact_check_report:
            return "Summarization failed: No fact-checking report available."

        try:

            prompt = self.build_prompt(
                analysis_text,
                fact_check_report
            )

            print("\nGenerating Research Summary...")
            print("Processing analysis and fact-checking results...\n")

            response = self.llm.invoke(prompt)

            content = response.content

            # Handle different response formats
            if isinstance(content, list):

                text_parts = []

                for item in content:

                    if isinstance(item, dict):

                        text_parts.append(
                            item.get("text", "")
                        )

                    elif isinstance(item, str):

                        text_parts.append(item)

                content = "\n".join(text_parts)

            if not isinstance(content, str):
                content = str(content)

            content = content.strip()

            # ------------------------------------------
            # RESPONSE METADATA
            # ------------------------------------------

            metadata = getattr(
                response,
                "response_metadata",
                {}
            )

            finish_reason = metadata.get(
                "finish_reason",
                "unknown"
            )

            # ------------------------------------------
            # EMPTY RESPONSE CHECK
            # ------------------------------------------

            if not content:

                print("\nWARNING: Empty AI response.")

                print(
                    "Finish Reason:",
                    finish_reason
                )

                print(
                    "Response Metadata:",
                    metadata
                )

                return (
                    "Summarization failed: Empty AI response. "
                    f"Finish reason: {finish_reason}"
                )

            # ------------------------------------------
            # OUTPUT VALIDATION
            # ------------------------------------------

            if len(content) < 50:

                print(
                    "\nWARNING: Summary response is too short."
                )

                return (
                    "Summarization failed: "
                    "AI returned an incomplete summary."
                )

            if finish_reason == "length":

                print(
                    "\nWARNING: Summary may have been truncated "
                    "because the token limit was reached."
                )

            print("\nResearch Summary Generated Successfully!")

            print(
                "Summary Characters:",
                len(content)
            )

            print(
                "Finish Reason:",
                finish_reason
            )

            return content

        except Exception as error:

            print("\nSummarization Agent Error:")

            print(
                type(error).__name__,
                str(error)
            )

            return (
                f"Summarization failed: "
                f"{type(error).__name__}: {error}"
            )


# --------------------------------------------------
# STANDALONE TEST
# --------------------------------------------------

if __name__ == "__main__":

    print(
        "\n========== SUMMARIZATION AGENT TEST ==========\n"
    )

    sample_analysis = """
    Artificial Intelligence is a field of computer science
    that enables machines to perform tasks requiring human intelligence.

    Machine Learning is a subset of Artificial Intelligence.
    It allows computer systems to learn patterns from data.

    AI applications include language processing, image recognition,
    automation and decision support.

    Machine Learning models depend on training data and model design.
    Their accuracy can vary depending on the dataset and task.
    """

    sample_fact_check_report = """
    FACT-CHECKING REPORT

    1. AI is a field of computer science.
    Verification: SUPPORTED

    Evidence:
    The provided source describes AI as a field of computer science.

    2. Machine Learning is a subset of AI.
    Verification: SUPPORTED

    Evidence:
    The provided source identifies ML as a subset of AI.

    3. Every ML model achieves 99% accuracy.
    Verification: UNSUPPORTED

    Evidence:
    The provided sources do not establish a guaranteed accuracy rate.

    OVERALL RESULT:

    Supported Claims: 2
    Unsupported Claims: 1

    Final Assessment:
    The definitions of AI and ML are supported.
    The claim about guaranteed 99% accuracy is unsupported.
    """

    try:

        summarizer = SummarizationAgent()

        summary = summarizer.summarize(
            analysis_text=sample_analysis,
            fact_check_report=sample_fact_check_report
        )

        print(
            "\n========== FINAL RESEARCH SUMMARY ==========\n"
        )

        print(summary)

        print(
            "\n========== TEST FINISHED ==========\n"
        )

    except Exception as error:

        print("\nTEST FAILED")

        print(
            type(error).__name__,
            str(error)
        )