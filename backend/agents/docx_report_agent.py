from pathlib import Path
from datetime import datetime
from uuid import uuid4
from urllib.parse import urlparse
import re

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE


# =====================================================
# PROJECT CONFIGURATION
# =====================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

REPORT_DIR = PROJECT_ROOT / "generated_reports"

REPORT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# =====================================================
# COLOR CONFIGURATION
# =====================================================

NAVY = RGBColor(31, 55, 85)
BLUE = RGBColor(31, 78, 121)
DARK = RGBColor(45, 45, 45)
GREY = RGBColor(100, 100, 100)
LIGHT_GREY = "EAF0F6"
WHITE = RGBColor(255, 255, 255)


# =====================================================
# WORD REPORT GENERATION AGENT
# =====================================================

class WordReportGenerationAgent:

    def __init__(self):

        self.document = None

    # =================================================
    # 1. DOCUMENT SETUP
    # =================================================

    def setup_document(self):

        self.document = Document()

        section = self.document.sections[0]

        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)

        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.75)

        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)

        section.different_first_page_header_footer = True

        styles = self.document.styles

        # ---------------------------------------------
        # NORMAL STYLE
        # ---------------------------------------------

        normal = styles["Normal"]

        normal.font.name = "Times New Roman"
        normal.font.size = Pt(11)
        normal.font.color.rgb = DARK

        normal.paragraph_format.line_spacing = 1.15
        normal.paragraph_format.space_after = Pt(7)

        # ---------------------------------------------
        # HEADING STYLES
        # ---------------------------------------------

        heading_config = [
            ("Heading 1", 19, BLUE),
            ("Heading 2", 15, NAVY),
            ("Heading 3", 12, DARK)
        ]

        for name, size, color in heading_config:

            style = styles[name]

            style.font.name = "Times New Roman"
            style.font.size = Pt(size)
            style.font.bold = True
            style.font.color.rgb = color

            style.paragraph_format.space_before = Pt(14)
            style.paragraph_format.space_after = Pt(7)

            style.paragraph_format.keep_with_next = True

        # ---------------------------------------------
        # CUSTOM SMALL TEXT STYLE
        # ---------------------------------------------

        if "Source Details" not in styles:

            source_style = styles.add_style(
                "Source Details",
                WD_STYLE_TYPE.PARAGRAPH
            )

            source_style.font.name = "Times New Roman"
            source_style.font.size = Pt(9)
            source_style.font.color.rgb = GREY

            source_style.paragraph_format.space_after = Pt(4)

        # ---------------------------------------------
        # DOCUMENT PROPERTIES
        # ---------------------------------------------

        properties = self.document.core_properties

        properties.title = "AI Research Report"

        properties.subject = (
            "Research report generated using "
            "Multi-Agent AI Research System"
        )

        properties.author = (
            "Multi-Agent AI Research System"
        )

        properties.keywords = (
            "AI, Research, Analysis, Fact Checking"
        )

    # =================================================
    # 2. XML HELPER
    # =================================================

    def set_cell_shading(self, cell, fill):

        shading = OxmlElement("w:shd")

        shading.set(
            qn("w:fill"),
            fill
        )

        cell._tc.get_or_add_tcPr().append(shading)

    # =================================================
    # 3. PAGE NUMBER FIELD
    # =================================================

    def add_page_number(self, paragraph):

        run = paragraph.add_run()

        begin = OxmlElement("w:fldChar")
        begin.set(qn("w:fldCharType"), "begin")

        instruction = OxmlElement("w:instrText")
        instruction.set(qn("xml:space"), "preserve")
        instruction.text = " PAGE "

        separate = OxmlElement("w:fldChar")
        separate.set(qn("w:fldCharType"), "separate")

        text = OxmlElement("w:t")
        text.text = "1"

        end = OxmlElement("w:fldChar")
        end.set(qn("w:fldCharType"), "end")

        run._r.append(begin)
        run._r.append(instruction)
        run._r.append(separate)
        run._r.append(text)
        run._r.append(end)

        run.font.name = "Times New Roman"
        run.font.size = Pt(9)

    # =================================================
    # 4. HEADER AND FOOTER
    # =================================================

    def add_header_footer(self):

        for section in self.document.sections:

            # HEADER
            header = section.header

            paragraph = header.paragraphs[0]

            paragraph.alignment = (
                WD_ALIGN_PARAGRAPH.RIGHT
            )

            run = paragraph.add_run(
                "MULTI-AGENT AI RESEARCH SYSTEM"
            )

            run.font.name = "Times New Roman"
            run.font.size = Pt(9)
            run.font.color.rgb = GREY

            # HEADER BOTTOM BORDER
            p_pr = paragraph._p.get_or_add_pPr()

            p_bdr = OxmlElement("w:pBdr")

            bottom = OxmlElement("w:bottom")

            bottom.set(qn("w:val"), "single")
            bottom.set(qn("w:sz"), "6")
            bottom.set(qn("w:space"), "5")
            bottom.set(qn("w:color"), "D9E2F3")

            p_bdr.append(bottom)

            p_pr.append(p_bdr)

            # FOOTER
            footer = section.footer

            paragraph = footer.paragraphs[0]

            paragraph.alignment = (
                WD_ALIGN_PARAGRAPH.CENTER
            )

            run = paragraph.add_run("Page ")

            run.font.name = "Times New Roman"
            run.font.size = Pt(9)

            self.add_page_number(paragraph)

    # =================================================
    # 5. HYPERLINK HELPER
    # =================================================

    def add_hyperlink(
        self,
        paragraph,
        text,
        url
    ):

        if not url:
            return

        try:

            parsed = urlparse(str(url))

            if parsed.scheme not in ("http", "https"):
                paragraph.add_run(str(text))
                return

            relationship_id = (
                paragraph.part.relate_to(
                    str(url),
                    "http://schemas.openxmlformats.org/"
                    "officeDocument/2006/relationships/hyperlink",
                    is_external=True
                )
            )

            hyperlink = OxmlElement("w:hyperlink")

            hyperlink.set(
                qn("r:id"),
                relationship_id
            )

            run = OxmlElement("w:r")

            properties = OxmlElement("w:rPr")

            color = OxmlElement("w:color")
            color.set(qn("w:val"), "0563C1")

            underline = OxmlElement("w:u")
            underline.set(qn("w:val"), "single")

            properties.append(color)
            properties.append(underline)

            run.append(properties)

            text_element = OxmlElement("w:t")
            text_element.text = str(text)

            run.append(text_element)

            hyperlink.append(run)

            paragraph._p.append(hyperlink)

        except Exception:

            paragraph.add_run(str(text))

    # =================================================
    # 6. COVER PAGE
    # =================================================

    def add_cover_page(self, topic):

        for _ in range(5):
            self.document.add_paragraph("")

        # REPORT LABEL
        label = self.document.add_paragraph()

        label.alignment = WD_ALIGN_PARAGRAPH.CENTER

        run = label.add_run(
            "MULTI-AGENT AI RESEARCH SYSTEM"
        )

        run.bold = True
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
        run.font.color.rgb = BLUE

        self.document.add_paragraph("")

        # MAIN TITLE
        title = self.document.add_paragraph()

        title.alignment = WD_ALIGN_PARAGRAPH.CENTER

        title.paragraph_format.space_before = Pt(20)
        title.paragraph_format.space_after = Pt(15)

        run = title.add_run("RESEARCH REPORT")

        run.bold = True
        run.font.name = "Times New Roman"
        run.font.size = Pt(30)
        run.font.color.rgb = NAVY

        # DIVIDER
        divider = self.document.add_paragraph()

        divider.alignment = WD_ALIGN_PARAGRAPH.CENTER

        run = divider.add_run(
            "________________________________"
        )

        run.font.color.rgb = BLUE
        run.font.size = Pt(14)

        # TOPIC
        subtitle = self.document.add_paragraph()

        subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

        subtitle.paragraph_format.space_before = Pt(20)
        subtitle.paragraph_format.space_after = Pt(20)

        run = subtitle.add_run(str(topic))

        run.bold = True
        run.font.name = "Times New Roman"
        run.font.size = Pt(20)
        run.font.color.rgb = DARK

        # DESCRIPTION
        description = self.document.add_paragraph()

        description.alignment = WD_ALIGN_PARAGRAPH.CENTER

        run = description.add_run(
            "AI-Powered Research, Analysis "
            "and Fact Verification"
        )

        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
        run.font.color.rgb = GREY

        for _ in range(3):
            self.document.add_paragraph("")

        # REPORT INFORMATION
        info_table = self.document.add_table(
            rows=2,
            cols=2
        )

        info_table.alignment = WD_TABLE_ALIGNMENT.CENTER

        info_table.autofit = False

        info_table.columns[0].width = Inches(2.0)
        info_table.columns[1].width = Inches(3.8)

        information = [
            ("Report Type", "AI Research Report"),
            (
                "Generated Date",
                datetime.now().strftime("%d %B %Y")
            )
        ]

        for row, values in zip(
            info_table.rows,
            information
        ):

            for index, value in enumerate(values):

                cell = row.cells[index]

                cell.text = value

                cell.vertical_alignment = (
                    WD_CELL_VERTICAL_ALIGNMENT.CENTER
                )

                if index == 0:

                    self.set_cell_shading(
                        cell,
                        LIGHT_GREY
                    )

                    for paragraph in cell.paragraphs:

                        for run in paragraph.runs:

                            run.bold = True
                            run.font.color.rgb = NAVY

                for paragraph in cell.paragraphs:

                    for run in paragraph.runs:

                        run.font.name = "Times New Roman"
                        run.font.size = Pt(10)

        self.document.add_paragraph("")

        footer_text = self.document.add_paragraph()

        footer_text.alignment = WD_ALIGN_PARAGRAPH.CENTER

        run = footer_text.add_run(
            "Generated by Multi-Agent AI Research System"
        )

        run.font.size = Pt(10)
        run.font.color.rgb = GREY

        self.document.add_page_break()

    # =================================================
    # 7. TABLE OF CONTENTS
    # =================================================

    def add_table_of_contents(self):

        self.document.add_heading(
            "Table of Contents",
            level=1
        )

        paragraph = self.document.add_paragraph()

        run = paragraph.add_run()

        field_begin = OxmlElement("w:fldChar")
        field_begin.set(
            qn("w:fldCharType"),
            "begin"
        )

        field_instruction = OxmlElement("w:instrText")
        field_instruction.set(
            qn("xml:space"),
            "preserve"
        )

        field_instruction.text = (
            ' TOC \\o "1-3" \\h \\z \\u '
        )

        field_separate = OxmlElement("w:fldChar")
        field_separate.set(
            qn("w:fldCharType"),
            "separate"
        )

        placeholder = OxmlElement("w:t")
        placeholder.text = (
            "Open this document in Microsoft Word, "
            "right-click here and select Update Field "
            "to generate the Table of Contents."
        )

        field_end = OxmlElement("w:fldChar")
        field_end.set(
            qn("w:fldCharType"),
            "end"
        )

        run._r.append(field_begin)
        run._r.append(field_instruction)
        run._r.append(field_separate)
        run._r.append(placeholder)
        run._r.append(field_end)

        self.document.add_page_break()

    # =================================================
    # 8. INLINE FORMATTING
    # =================================================

    def add_inline_formatting(
        self,
        paragraph,
        text
    ):

        pattern = r"(\*\*.*?\*\*|\*.*?\*)"

        parts = re.split(pattern, str(text))

        for part in parts:

            if not part:
                continue

            if (
                part.startswith("**")
                and part.endswith("**")
            ):

                run = paragraph.add_run(
                    part[2:-2]
                )

                run.bold = True

            elif (
                part.startswith("*")
                and part.endswith("*")
            ):

                run = paragraph.add_run(
                    part[1:-1]
                )

                run.italic = True

            else:

                paragraph.add_run(part)

    # =================================================
    # 9. FORMATTED CONTENT
    # =================================================

    def add_formatted_text(self, content):

        if content is None:
            return

        if isinstance(content, dict):

            for key, value in content.items():

                paragraph = self.document.add_paragraph()

                run = paragraph.add_run(
                    f"{key}: "
                )

                run.bold = True

                paragraph.add_run(
                    str(value)
                )

            return

        if isinstance(content, list):

            for item in content:

                if isinstance(item, dict):

                    title = item.get("title")
                    url = item.get("url")
                    text = item.get("content")

                    if title:

                        self.document.add_heading(
                            str(title),
                            level=3
                        )

                    if url:

                        paragraph = self.document.add_paragraph()

                        paragraph.add_run("URL: ")

                        self.add_hyperlink(
                            paragraph,
                            str(url),
                            str(url)
                        )

                    if text:

                        self.add_formatted_text(text)

                else:

                    self.document.add_paragraph(
                        str(item),
                        style="List Bullet"
                    )

            return

        text = str(content)

        lines = text.splitlines()

        for raw_line in lines:

            line = raw_line.strip()

            if not line:
                continue

            # MARKDOWN HEADINGS
            if line.startswith("### "):

                self.document.add_heading(
                    line[4:],
                    level=3
                )

            elif line.startswith("## "):

                self.document.add_heading(
                    line[3:],
                    level=2
                )

            elif line.startswith("# "):

                self.document.add_heading(
                    line[2:],
                    level=1
                )

            # BULLET LIST
            elif line.startswith(("- ", "* ")):

                paragraph = self.document.add_paragraph(
                    style="List Bullet"
                )

                self.add_inline_formatting(
                    paragraph,
                    line[2:]
                )

            # NUMBERED LIST
            elif re.match(
                r"^\d+[\.\)]\s+",
                line
            ):

                value = re.sub(
                    r"^\d+[\.\)]\s+",
                    "",
                    line
                )

                paragraph = self.document.add_paragraph(
                    style="List Number"
                )

                self.add_inline_formatting(
                    paragraph,
                    value
                )

            # NORMAL PARAGRAPH
            else:

                paragraph = self.document.add_paragraph()

                paragraph.alignment = (
                    WD_ALIGN_PARAGRAPH.JUSTIFY
                )

                self.add_inline_formatting(
                    paragraph,
                    line
                )

    # =================================================
    # 10. RESEARCH SOURCES
    # =================================================

    def add_sources(self, research_results):

        self.document.add_heading(
            "5. Research Sources",
            level=1
        )

        if not research_results:

            self.document.add_paragraph(
                "No source information was available."
            )

            return

        for index, source in enumerate(
            research_results,
            start=1
        ):

            if not isinstance(source, dict):

                self.document.add_paragraph(
                    str(source),
                    style="List Number"
                )

                continue

            title = source.get(
                "title",
                f"Source {index}"
            )

            url = source.get("url", "")

            word_count = source.get("word_count")

            # SOURCE TITLE
            self.document.add_heading(
                f"{index}. {title}",
                level=2
            )

            # SOURCE URL
            if url:

                paragraph = self.document.add_paragraph()

                run = paragraph.add_run("Source URL: ")

                run.bold = True

                self.add_hyperlink(
                    paragraph,
                    str(url),
                    str(url)
                )

            # WORD COUNT
            if word_count is not None:

                paragraph = self.document.add_paragraph(
                    style="Source Details"
                )

                paragraph.add_run(
                    f"Extracted Words: {word_count}"
                )

            # SOURCE CONTENT
            content = source.get("content", "")

            if content:

                paragraph = self.document.add_paragraph()

                paragraph.alignment = (
                    WD_ALIGN_PARAGRAPH.JUSTIFY
                )

                self.add_inline_formatting(
                    paragraph,
                    str(content).strip()
                )

    # =================================================
    # 11. SECTION HELPER
    # =================================================

    def add_section(
        self,
        title,
        content,
        level=1
    ):

        self.document.add_heading(
            title,
            level=level
        )

        if content:

            self.add_formatted_text(content)

        else:

            self.document.add_paragraph(
                "No information available for this section."
            )

    # =================================================
    # 12. MAIN REPORT GENERATOR
    # =================================================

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
                "Report topic cannot be empty."
            )

        self.setup_document()

        self.add_header_footer()

        # COVER PAGE
        self.add_cover_page(topic)

        # TABLE OF CONTENTS
        self.add_table_of_contents()

        # 1. EXECUTIVE SUMMARY
        self.add_section(
            "1. Executive Summary",
            summary
        )

        # 2. RESEARCH FINDINGS
        self.add_section(
            "2. Research Findings",
            research_results
        )

        # 3. DETAILED ANALYSIS
        self.add_section(
            "3. Detailed Analysis",
            analysis
        )

        # 4. FACT CHECKING
        self.add_section(
            "4. Fact Checking Report",
            fact_check_report
        )

        # 5. RESEARCH SOURCES
        self.add_sources(research_results)

        # 6. CONCLUSION
        self.add_section(
            "6. Conclusion",
            summary
        )

        # DOCUMENT SAVE
        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        unique_id = uuid4().hex[:8]

        filename = (
            f"Research_Report_{timestamp}_{unique_id}.docx"
        )

        report_path = REPORT_DIR / filename

        self.document.save(
            str(report_path)
        )

        if not report_path.exists():

            raise RuntimeError(
                "Word report could not be saved."
            )

        if report_path.stat().st_size == 0:

            raise RuntimeError(
                "Generated Word report is empty."
            )

        return str(report_path)