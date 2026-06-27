from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
from datetime import datetime

def generate_pdf_report(result):
    os.makedirs("reports", exist_ok=True)

    filename = f"reports/report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    c = canvas.Canvas(filename, pagesize=letter)

    y = 750

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "Smart Plant Disease Analysis Report")
    y -= 40

    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Disease Name: {result.get('disease_name')}")
    y -= 25
    c.drawString(50, y, f"Type: {result.get('disease_type')}")
    y -= 25
    c.drawString(50, y, f"Severity: {result.get('severity')}")
    y -= 25
    c.drawString(50, y, f"Confidence: {result.get('confidence')}%")
    y -= 25
    c.drawString(50, y, f"Timestamp: {result.get('analysis_timestamp')}")
    y -= 40

    if result.get("symptoms"):
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, y, "Symptoms:")
        y -= 25
        c.setFont("Helvetica", 12)
        for s in result.get("symptoms", []):
            c.drawString(60, y, f"- {s}")
            y -= 20

    y -= 20

    if result.get("treatment"):
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, y, "Treatment:")
        y -= 25
        c.setFont("Helvetica", 12)
        for t in result.get("treatment", []):
            c.drawString(60, y, f"- {t}")
            y -= 20

    c.save()

    return filename