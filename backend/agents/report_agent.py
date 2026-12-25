from pathlib import Path
from datetime import datetime
from uuid import uuid4
from xml.sax.saxutils import escape
from urllib.parse import urlparse

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.units import inch

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    KeepTogether
)


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]

REPORT_DIR = BASE_DIR / "generated_reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)


class ReportGenerationAgent:

    def __init__(self):

        self.register_fonts()
        self.create_styles()

    # --------------------------------------------------
    # PORTABLE FONT REGISTRATION
    # --------------------------------------------------

    def register_fonts(self):

        registered = pdfmetrics.getRegisteredFontNames()

        # Default built-in ReportLab Times fonts.
        font_mapping = {
            "TimesNewRoman": "Times-Roman",
            "TimesNewRoman-Bold": "Times-Bold",
            "TimesNewRoman-Italic": "Times-Italic",
            "TimesNewRoman-BoldItalic": "Times-BoldItalic"
        }

        # Possible font directories.
        possible_font_dirs = [

            # Windows
            Path("C:/Windows/Fonts"),

            # Linux
            Path("/usr/share/fonts/truetype/msttcorefonts"),
            Path("/usr/share/fonts/truetype/msttcorefonts"),

            # Project bundled fonts
            BASE_DIR / "fonts",
            BASE_DIR / "backend" / "fonts",
            BASE_DIR / "backend" / "agents" / "fonts"
        ]

        font_files = {
            "TimesNewRoman": "times.ttf",
            "TimesNewRoman-Bold": "timesbd.ttf",
            "TimesNewRoman-Italic": "timesi.ttf",
            "TimesNewRoman-BoldItalic": "timesbi.ttf"
        }

        found_all_fonts = True

        for font_name, filename in font_files.items():

            font_path = None

            for font_dir in possible_font_dirs:

                candidate = font_dir / filename

                if candidate.exists():

                    font_path = candidate
                    break

            if font_path:

                if font_name not in registered:

                    try:

                        pdfmetrics.registerFont(
                            TTFont(
                                font_name,
                                str(font_path)
                            )
                        )

                        print(
                            f"Registered font: {font_name}"
                        )

                    except Exception as error:

                        print(
                            f"Font registration failed: {error}"
                        )

                        found_all_fonts = False

                font_mapping[font_name] = font_name

            else:

                found_all_fonts = False

        # If any font is missing, use built-in Times fonts
        # for consistent cross-platform PDF generation.

        if not found_all_fonts:

            print(
                "Custom Times New Roman fonts unavailable."
            )

            print(
                "Using ReportLab built-in Times fonts."
            )

            font_mapping = {
                "TimesNewRoman": "Times-Roman",
                "TimesNewRoman-Bold": "Times-Bold",
                "TimesNewRoman-Italic": "Times-Italic",
                "TimesNewRoman-BoldItalic": "Times-BoldItalic"
            }

        self.fonts = font_mapping

        pdfmetrics.registerFontFamily(
            "TimesNewRoman",
            normal=self.fonts["TimesNewRoman"],
            bold=self.fonts["TimesNewRoman-Bold"],
            italic=self.fonts["TimesNewRoman-Italic"],
            boldItalic=self.fonts["TimesNewRoman-BoldItalic"]
        )

        print("PDF fonts initialized successfully.")

    # --------------------------------------------------
    # PDF STYLES
    # --------------------------------------------------

    def create_styles(self):

        navy = colors.HexColor("#17365D")
        dark = colors.HexColor("#222222")

        normal_font = self.fonts["TimesNewRoman"]
        bold_font = self.fonts["TimesNewRoman-Bold"]

        self.cover_title = ParagraphStyle(
            "CoverTitle",
            fontName=bold_font,
            fontSize=24,
            leading=32,
            alignment=TA_CENTER,
            textColor=navy,
            spaceAfter=15
        )

        self.page_title = ParagraphStyle(
            "PageTitle",
            fontName=bold_font,
            fontSize=17,
            leading=23,
            alignment=TA_LEFT,
            textColor=navy,
            spaceBefore=5,
            spaceAfter=18,
            keepWithNext=True
        )

        self.heading = ParagraphStyle(
            "Heading",
            fontName=bold_font,
            fontSize=14,
            leading=20,
            textColor=navy,
            spaceBefore=12,
            spaceAfter=8,
            keepWithNext=True
        )

        self.subheading = ParagraphStyle(
            "SubHeading",
            fontName=bold_font,
            fontSize=12,
            leading=17,
            textColor=dark,
            spaceBefore=9,
            spaceAfter=6,
            keepWithNext=True
        )

        self.body = ParagraphStyle(
            "Body",
            fontName=normal_font,
            fontSize=12,
            leading=18,
            alignment=TA_JUSTIFY,
            textColor=dark,
            spaceAfter=9,
            splitLongWords=True
        )

        self.bullet = ParagraphStyle(
            "Bullet",
            parent=self.body,
            leftIndent=15,
            firstLineIndent=-10,
            spaceAfter=7
        )

        self.source = ParagraphStyle(
            "Source",
            fontName=normal_font,
            fontSize=10.5,
            leading=15,
            alignment=TA_LEFT,
            textColor=dark,
            spaceAfter=6,
            splitLongWords=True
        )

        self.cover_info = ParagraphStyle(
            "CoverInfo",
            fontName=normal_font,
            fontSize=13,
            leading=21,
            alignment=TA_CENTER,
            textColor=dark,
            spaceAfter=12
        )

        self.toc_style = ParagraphStyle(
            "TOC",
            fontName=normal_font,
            fontSize=12,
            leading=25,
            textColor=dark,
            leftIndent=12
        )

    # --------------------------------------------------
    # PAGE DESIGN
    # --------------------------------------------------

    def add_page_design(self, canvas, document):

        canvas.saveState()

        width, height = A4

        canvas.setStrokeColor(
            colors.HexColor("#17365D")
        )

        canvas.setLineWidth(1.2)

        canvas.rect(
            28,
            28,
            width - 56,
            height - 56
        )

        canvas.setStrokeColor(
            colors.HexColor("#AAB7C4")
        )

        canvas.setLineWidth(0.4)

        canvas.rect(
            33,
            33,
            width - 66,
            height - 66
        )

        # Header

        if document.page > 1:

            canvas.setFont(
                self.fonts["TimesNewRoman"],
                9
            )

            canvas.setFillColor(
                colors.HexColor("#777777")
            )

            canvas.drawString(
                65,
                height - 45,
                "MULTI-AGENT AI RESEARCH SYSTEM"
            )

        # Footer

        canvas.setStrokeColor(
            colors.HexColor("#CCCCCC")
        )

        canvas.line(
            55,
            48,
            width - 55,
            48
        )

        canvas.setFont(
            self.fonts["TimesNewRoman"],
            10
        )

        canvas.setFillColor(
            colors.HexColor("#555555")
        )

        canvas.drawCentredString(
            width / 2,
            34,
            f"Page {document.page}"
        )

        canvas.restoreState()

    # --------------------------------------------------
    # URL VALIDATION
    # --------------------------------------------------

    def is_valid_url(self, url):

        try:

            parsed = urlparse(str(url).strip())

            return (
                parsed.scheme in ("http", "https")
                and bool(parsed.netloc)
            )

        except Exception:

            return False

    # --------------------------------------------------
    # MARKDOWN SECTION EXTRACTION
    # --------------------------------------------------

    def extract_section(self, text, keywords):

        if not text:
            return ""

        lines = str(text).splitlines()

        sections = []
        capturing = False

        for line in lines:

            stripped = line.strip()

            if stripped.startswith("#"):

                heading = (
                    stripped.lstrip("#")
                    .strip()
                    .lower()
                )

                if any(
                    word in heading
                    for word in keywords
                ):

                    capturing = True
                    sections.append(line)
                    continue

                if capturing:
                    break

            elif capturing:

                sections.append(line)

        return "\n".join(sections).strip()

    # --------------------------------------------------
    # SPLIT ANALYSIS
    # --------------------------------------------------

    def split_analysis(self, analysis):

        if not analysis:
            return "", ""

        lines = str(analysis).splitlines()

        if len(lines) < 2:
            return str(analysis), ""

        midpoint = len(lines) // 2

        split_index = midpoint

        for index in range(
            midpoint,
            min(midpoint + 15, len(lines))
        ):

            if not lines[index].strip():

                split_index = index
                break

        first_part = "\n".join(
            lines[:split_index]
        ).strip()

        second_part = "\n".join(
            lines[split_index:]
        ).strip()

        return first_part, second_part

    # --------------------------------------------------
    # ADD TEXT
    # --------------------------------------------------

    def add_text(self, story, text):

        if text is None or text == "":

            story.append(
                Paragraph(
                    "No information was provided for this section.",
                    self.body
                )
            )

            return

        if isinstance(text, dict):

            self.add_structured_data(
                story,
                text
            )

            return

        text = str(text)

        for line in text.splitlines():

            line = line.strip()

            if not line:

                story.append(
                    Spacer(1, 5)
                )

                continue

            # Markdown headings

            if line.startswith("#"):

                heading_text = (
                    line.lstrip("#").strip()
                )

                if heading_text:

                    story.append(
                        Paragraph(
                            escape(heading_text),
                            self.heading
                        )
                    )

            # Bullet points

            elif line.startswith(("- ", "* ", "• ")):

                content = line[2:].strip()

                story.append(
                    Paragraph(
                        f"&#8226;&nbsp;&nbsp;{escape(content)}",
                        self.bullet
                    )
                )

            # Numbered lists

            elif (
                len(line) > 2
                and line[0].isdigit()
                and line[1] in ".)"
            ):

                story.append(
                    Paragraph(
                        escape(line),
                        self.body
                    )
                )

            # Bold labels

            elif line.startswith("**") and line.endswith("**"):

                label = line.strip("*").strip()

                story.append(
                    Paragraph(
                        escape(label),
                        self.subheading
                    )
                )

            else:

                story.append(
                    Paragraph(
                        escape(line),
                        self.body
                    )
                )

    # --------------------------------------------------
    # STRUCTURED DATA
    # --------------------------------------------------

    def add_structured_data(self, story, data):

        for key, value in data.items():

            story.append(
                Paragraph(
                    escape(
                        str(key).replace(
                            "_", " "
                        ).title()
                    ),
                    self.subheading
                )
            )

            if isinstance(value, dict):

                self.add_structured_data(
                    story,
                    value
                )

            elif isinstance(value, list):

                for item in value:

                    if isinstance(item, dict):

                        self.add_structured_data(
                            story,
                            item
                        )

                    else:

                        story.append(
                            Paragraph(
                                f"&#8226;&nbsp;&nbsp;{escape(str(item))}",
                                self.bullet
                            )
                        )

            else:

                story.append(
                    Paragraph(
                        escape(str(value)),
                        self.body
                    )
                )

    # --------------------------------------------------
    # PAGE TITLE
    # --------------------------------------------------

    def add_page_title(self, story, title):

        story.append(
            Paragraph(
                escape(title),
                self.page_title
            )
        )

    # --------------------------------------------------
    # SOURCE SECTION
    # --------------------------------------------------

    def add_sources(self, story, research_results):

        if not research_results:

            self.add_text(
                story,
                "No research sources were provided."
            )

            return

        for index, result in enumerate(
            research_results,
            start=1
        ):

            if not isinstance(result, dict):
                continue

            title = escape(
                str(
                    result.get(
                        "title",
                        "Untitled Source"
                    )
                )
            )

            url = str(
                result.get("url", "")
            ).strip()

            content = str(
                result.get("content", "")
            ).strip()

            source_elements = []

            source_elements.append(
                Paragraph(
                    f"Source {index}: {title}",
                    self.subheading
                )
            )

            if url:

                if self.is_valid_url(url):

                    safe_url = escape(
                        url,
                        {
                            '"': "&quot;",
                            "'": "&#x27;"
                        }
                    )

                    source_elements.append(
                        Paragraph(
                            f'<link href="{safe_url}" color="blue">'
                            f'{escape(url)}</link>',
                            self.source
                        )
                    )

                else:

                    source_elements.append(
                        Paragraph(
                            escape(url),
                            self.source
                        )
                    )

            if content:

                source_elements.append(
                    Paragraph(
                        escape(content),
                        self.body
                    )
                )

            story.append(
                KeepTogether(source_elements)
            )

            story.append(
                Spacer(1, 10)
            )

    # --------------------------------------------------
    # GENERATE PDF
    # --------------------------------------------------

    def generate_report(
        self,
        topic,
        research_results,
        analysis,
        fact_check_report,
        summary
    ):

        if not topic:

            raise ValueError(
                "Research topic cannot be empty."
            )

        if not isinstance(research_results, list):

            raise ValueError(
                "Research results must be a list."
            )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        unique_id = uuid4().hex[:8]

        filename = (
            f"Research_Report_{timestamp}_{unique_id}.pdf"
        )

        file_path = REPORT_DIR / filename

        print(
            "\nGenerating Research Report..."
        )

        document = SimpleDocTemplate(
            str(file_path),
            pagesize=A4,
            rightMargin=65,
            leftMargin=65,
            topMargin=75,
            bottomMargin=65,
            title=f"Research Report - {topic}",
            author="Multi-Agent AI Research System",
            subject="AI Research Report"
        )

        story = []

        # Extract sections

        overview = self.extract_section(
            summary,
            ["research overview"]
        )

        findings = self.extract_section(
            summary,
            ["key findings"]
        )

        trends = self.extract_section(
            summary,
            [
                "technology trends",
                "important technology trends"
            ]
        )

        uncertain = self.extract_section(
            summary,
            ["uncertain", "unsupported"]
        )

        conflicts = self.extract_section(
            summary,
            ["conflicting information"]
        )

        limitations = self.extract_section(
            summary,
            [
                "research limitations",
                "limitations"
            ]
        )

        conclusion = self.extract_section(
            summary,
            [
                "final conclusion",
                "conclusion"
            ]
        )

        analysis_part_1, analysis_part_2 = (
            self.split_analysis(analysis)
        )

        # --------------------------------------------------
        # PAGE 1 - COVER PAGE
        # --------------------------------------------------

        story.append(
            Spacer(1, 1.5 * inch)
        )

        story.append(
            Paragraph(
                "MULTI-AGENT AI",
                self.cover_title
            )
        )

        story.append(
            Paragraph(
                "RESEARCH REPORT",
                self.cover_title
            )
        )

        story.append(
            Spacer(1, 35)
        )

        story.append(
            Paragraph(
                "________________________________________",
                self.cover_info
            )
        )

        story.append(
            Spacer(1, 35)
        )

        story.append(
            Paragraph(
                "<b>RESEARCH TOPIC</b>",
                self.cover_info
            )
        )

        story.append(
            Paragraph(
                escape(str(topic)),
                self.cover_info
            )
        )

        story.append(
            Spacer(1, 25)
        )

        story.append(
            Paragraph(
                "<b>GENERATED ON</b>",
                self.cover_info
            )
        )

        story.append(
            Paragraph(
                datetime.now().strftime(
                    "%d %B %Y, %I:%M %p"
                ),
                self.cover_info
            )
        )

        story.append(
            Spacer(1, 25)
        )

        story.append(
            Paragraph(
                f"<b>TOTAL RESEARCH SOURCES</b><br/>"
                f"{len(research_results)}",
                self.cover_info
            )
        )

        story.append(
            Spacer(1, 1.4 * inch)
        )

        story.append(
            Paragraph(
                "Generated by Multi-Agent AI Research System",
                self.cover_info
            )
        )

        story.append(PageBreak())

        # --------------------------------------------------
        # PAGE 2 - TABLE OF CONTENTS
        # --------------------------------------------------

        self.add_page_title(
            story,
            "TABLE OF CONTENTS"
        )

        toc_items = [
            "01. Cover Page",
            "02. Table of Contents",
            "03. Executive Summary and Research Overview",
            "04. Key Findings and Technology Trends",
            "05. Detailed Research Analysis - Part 1",
            "06. Detailed Research Analysis - Part 2",
            "07. Complete Fact-Checking Report",
            "08. Research Limitations and Unsupported Information",
            "09. Research Sources",
            "10. Conclusion and Future Scope"
        ]

        for item in toc_items:

            story.append(
                Paragraph(
                    escape(item),
                    self.toc_style
                )
            )

        story.append(
            Spacer(1, 30)
        )

        story.append(
            Paragraph(
                "REPORT INFORMATION",
                self.heading
            )
        )

        story.append(
            Paragraph(
                "This report is generated using a multi-agent "
                "research workflow involving source collection, "
                "analysis, fact-checking and summarization.",
                self.body
            )
        )

        story.append(PageBreak())

        # --------------------------------------------------
        # PAGE 3 - EXECUTIVE SUMMARY
        # --------------------------------------------------

        self.add_page_title(
            story,
            "EXECUTIVE SUMMARY AND RESEARCH OVERVIEW"
        )

        self.add_text(
            story,
            overview if overview else summary
        )

        story.append(PageBreak())

        # --------------------------------------------------
        # PAGE 4 - KEY FINDINGS AND TRENDS
        # --------------------------------------------------

        self.add_page_title(
            story,
            "KEY FINDINGS AND TECHNOLOGY TRENDS"
        )

        story.append(
            Paragraph(
                "Key Research Findings",
                self.heading
            )
        )

        self.add_text(
            story,
            findings if findings else
            "Key findings were not separately identified."
        )

        story.append(
            Spacer(1, 15)
        )

        story.append(
            Paragraph(
                "Important Technology Trends",
                self.heading
            )
        )

        self.add_text(
            story,
            trends if trends else
            "No separate technology trends were identified."
        )

        story.append(PageBreak())

        # --------------------------------------------------
        # PAGE 5 - ANALYSIS PART 1
        # --------------------------------------------------

        self.add_page_title(
            story,
            "DETAILED RESEARCH ANALYSIS - PART 1"
        )

        self.add_text(
            story,
            analysis_part_1
        )

        story.append(PageBreak())

        # --------------------------------------------------
        # PAGE 6 - ANALYSIS PART 2
        # --------------------------------------------------

        self.add_page_title(
            story,
            "DETAILED RESEARCH ANALYSIS - PART 2"
        )

        self.add_text(
            story,
            analysis_part_2
        )

        story.append(PageBreak())

        # --------------------------------------------------
        # PAGE 7 - FACT CHECKING
        # --------------------------------------------------

        self.add_page_title(
            story,
            "COMPLETE FACT-CHECKING REPORT"
        )

        self.add_text(
            story,
            fact_check_report
        )

        story.append(PageBreak())

        # --------------------------------------------------
        # PAGE 8 - LIMITATIONS
        # --------------------------------------------------

        self.add_page_title(
            story,
            "RESEARCH LIMITATIONS AND UNSUPPORTED INFORMATION"
        )

        story.append(
            Paragraph(
                "Uncertain or Unsupported Information",
                self.heading
            )
        )

        self.add_text(
            story,
            uncertain if uncertain else
            "No separate uncertainty section was provided."
        )

        story.append(
            Spacer(1, 12)
        )

        story.append(
            Paragraph(
                "Conflicting Information",
                self.heading
            )
        )

        self.add_text(
            story,
            conflicts if conflicts else
            "No conflicting information was identified."
        )

        story.append(
            Spacer(1, 12)
        )

        story.append(
            Paragraph(
                "Research Limitations",
                self.heading
            )
        )

        self.add_text(
            story,
            limitations if limitations else
            "Research limitations were not separately provided."
        )

        story.append(PageBreak())

        # --------------------------------------------------
        # PAGE 9 - SOURCES
        # --------------------------------------------------

        self.add_page_title(
            story,
            "RESEARCH SOURCES AND REFERENCES"
        )

        story.append(
            Paragraph(
                f"Total Sources Collected: {len(research_results)}",
                self.body
            )
        )

        self.add_sources(
            story,
            research_results
        )

        story.append(PageBreak())

        # --------------------------------------------------
        # PAGE 10 - CONCLUSION
        # --------------------------------------------------

        self.add_page_title(
            story,
            "CONCLUSION AND FUTURE SCOPE"
        )

        story.append(
            Paragraph(
                "Final Research Conclusion",
                self.heading
            )
        )

        self.add_text(
            story,
            conclusion if conclusion else
            "A separate conclusion was not provided."
        )

        story.append(
            Spacer(1, 20)
        )

        story.append(
            Paragraph(
                "Research Workflow",
                self.heading
            )
        )

        workflow_text = """
        This report was prepared through a multi-agent research process.
        The Research Agent collects relevant information and sources.
        The Analysis Agent examines the collected material.
        The Fact-Checking Agent evaluates important claims against
        available sources. The Summarization Agent organizes the
        findings into a structured research summary.
        """

        self.add_text(
            story,
            workflow_text
        )

        story.append(
            Spacer(1, 20)
        )

        story.append(
            Paragraph(
                "END OF RESEARCH REPORT",
                ParagraphStyle(
                    "EndStyle",
                    fontName=self.fonts["TimesNewRoman-Bold"],
                    fontSize=12,
                    alignment=TA_CENTER,
                    textColor=colors.HexColor("#17365D"),
                    spaceBefore=20
                )
            )
        )

        # --------------------------------------------------
        # BUILD PDF
        # --------------------------------------------------

        try:

            document.build(
                story,
                onFirstPage=self.add_page_design,
                onLaterPages=self.add_page_design
            )

            if not file_path.exists():

                raise RuntimeError(
                    "PDF file was not created."
                )

            file_size = file_path.stat().st_size

            if file_size == 0:

                raise RuntimeError(
                    "Generated PDF is empty."
                )

            print(
                "\nPDF GENERATED SUCCESSFULLY!"
            )

            print(
                "Report:",
                file_path
            )

            print(
                "File Size:",
                round(file_size / 1024, 2),
                "KB"
            )

            print(
                "\nTarget Pages: 10"
            )

            return str(file_path)

        except Exception as error:

            if file_path.exists():
                file_path.unlink()

            print(
                "\nPDF Generation Error:",
                type(error).__name__,
                str(error)
            )

            raise


# --------------------------------------------------
# STANDALONE TEST
# --------------------------------------------------

if __name__ == "__main__":

    print(
        "\n========== REPORT GENERATION TEST ==========\n"
    )

    report_agent = ReportGenerationAgent()

    sample_sources = [

        {
            "title": "Artificial Intelligence Research",
            "url": "https://example.com/ai",
            "content": (
                "Artificial Intelligence is a field of computer "
                "science focused on developing intelligent systems."
            )
        },

        {
            "title": "Machine Learning Research",
            "url": "https://example.com/ml",
            "content": (
                "Machine Learning enables systems to learn patterns "
                "from data and improve their performance."
            )
        },

        {
            "title": "Generative AI Research",
            "url": "https://example.com/genai",
            "content": (
                "Generative AI systems create new content using "
                "patterns learned from training data."
            )
        }

    ]

    sample_analysis = """
# Research Analysis

Artificial Intelligence is an important field of computer science.

## Major Developments

AI systems are used in different applications.

Machine Learning helps systems learn patterns from data.

## Generative AI

Generative AI can produce text and other forms of content.

## AI Automation

AI agents can support automated workflows.

## Applications

- Language processing
- Image recognition
- Data analysis
- Workflow automation

## Research Observations

AI development continues to create new research opportunities.
"""

    sample_fact_check = """
# Fact-Checking Report

## Claim 1

Claim: AI is a field of computer science.

Verification: SUPPORTED

Evidence: The supplied research material supports this definition.

## Claim 2

Claim: Machine Learning learns patterns from data.

Verification: SUPPORTED

Evidence: The supplied material describes learning from data.

## Claim 3

Claim: Every AI system has perfect accuracy.

Verification: UNSUPPORTED

Evidence: No source establishes this claim.
"""

    sample_summary = """
# RESEARCH SUMMARY

## 1. Research Overview

This research examines Artificial Intelligence,
Machine Learning and Generative AI.

## 2. Key Findings

- AI supports multiple applications.
- Machine Learning learns from data.
- Generative AI creates new content.
- AI agents can support automation.

## 3. Important Technology Trends

- Generative AI development.
- AI-powered workflow automation.
- Data-driven machine learning.

## 4. Uncertain or Unsupported Information

Claims about perfect accuracy are unsupported.

## 5. Conflicting Information

No conflicting information was identified.

## 6. Research Limitations

The research contains limited quantitative evidence.
Additional datasets and experiments are required.

## 7. Final Conclusion

AI and Machine Learning continue to develop.
Further research can examine their applications,
limitations and practical performance.
"""

    try:

        report_path = report_agent.generate_report(
            topic="Future of Artificial Intelligence",
            research_results=sample_sources,
            analysis=sample_analysis,
            fact_check_report=sample_fact_check,
            summary=sample_summary
        )

        print(
            "\nFinal PDF:",
            report_path
        )

        print(
            "\n========== TEST COMPLETED ==========\n"
        )

    except Exception as error:

        print(
            "\nTEST FAILED"
        )

        print(
            type(error).__name__,
            str(error)
        )