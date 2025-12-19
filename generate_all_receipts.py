import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from datetime import date
import os

# Load Excel
df = pd.read_excel("school-fee.xlsx")

# Output folder
OUTPUT_DIR = "fee_receipts"
os.makedirs(OUTPUT_DIR, exist_ok=True)

styles = getSampleStyleSheet()

for _, row in df.iterrows():
    student_id = row["Roll no."]
    file_path = f"{OUTPUT_DIR}/Receipt_{student_id}.pdf"

    pdf = SimpleDocTemplate(file_path, pagesize=A4)
    elements = []

    # School Header
    elements.append(Paragraph("<b>ABC Public School</b>", styles["Title"]))
    elements.append(Paragraph("Mahnar, Vaishali, Bihar", styles["Normal"]))
    elements.append(Spacer(1, 12))

    # Receipt Info
    elements.append(Paragraph(
        f"Receipt No: RCP-{student_id} &nbsp;&nbsp;&nbsp; Date: {date.today().strftime('%d-%m-%Y')}",
        styles["Normal"]
    ))
    elements.append(Spacer(1, 12))

    # Student Details Table
    student_table = Table([
        ["Student Name", row["Name"]],
        ["Class", row["Class"]],
        ["Parent Name", row["Parent_name"]],
        ["Phone", row["Phone number"]],
    ], colWidths=[150, 300])

    student_table.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("BACKGROUND", (0,0), (0,-1), colors.lightgrey),
    ]))

    elements.append(student_table)
    elements.append(Spacer(1, 15))

    # Fee Details Table
    fee_table = Table([
        ["Total Fee", f"₹ {row['Total Fees']}"],
        ["Fee Paid", f"₹ {row['Fees_paid']}"],
        ["Due Amount", f"₹ {row['Due_Amount']}"],
        ["Payment Mode", row["Payment_mode"]],
    ], colWidths=[150, 300])

    fee_table.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("BACKGROUND", (0,0), (0,-1), colors.lightgrey),
        ("TEXTCOLOR", (1,2), (1,2), colors.red),
    ]))

    elements.append(fee_table)
    elements.append(Spacer(1, 30))

    # Signature
    elements.append(Paragraph("Authorized Signature", styles["Normal"]))
    elements.append(Spacer(1, 30))
    elements.append(Paragraph("__________________________", styles["Normal"]))

    pdf.build(elements)

print("✅ All PDF fee receipts generated successfully!")
