from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

def create_pdf_report(result, filename="meeting_report.pdf"):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            result.get("title","Meeting Report"),
            styles["Title"]
        )
    )

    content.append(Spacer(1,12))

    sections = [
        ("Summary", result.get("summary","")),
        ("Action Items", result.get("action_items","")),
        ("Key Decisions", result.get("key_decisions","")),
        ("Open Questions", result.get("open_questions",""))
    ]

    for title,text in sections:

        content.append(
            Paragraph(title, styles["Heading2"])
        )

        content.append(
            Paragraph(
                str(text).replace("\n","<br/>"),
                styles["BodyText"]
            )
        )

        content.append(
            Spacer(1,10)
        )

    doc.build(content)

    return filename