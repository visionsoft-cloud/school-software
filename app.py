from flask import Flask, render_template, request
import pandas as pd
from datetime import date

app = Flask(__name__)

EXCEL_FILE = "school-fee.xlsx"

def get_student(student_id):
    df = pd.read_excel(EXCEL_FILE)
    student = df[df["Roll no."] == student_id]

    if student.empty:
        return None

    row = student.iloc[0]
    return {
        "school_name": "ABC Public School",
        "school_address": "Mahnar, Vaishali, Bihar",
        "receipt_no": f"RCP-{student_id}",
        "date": date.today().strftime("%d-%m-%Y"),
        "student_name": row["Name"],
        "class": row["Class"],
        "parent_name": row["Parent_name"],
        "phone": row["Phone number"],
        "total_fee": row["Total Fees"],
        "fee_paid": row["Fees_paid"],
        "due_amount": row["Due_Amount"],
        "payment_mode": row["Payment_mode"]
    }

@app.route("/receipt/<student_id>")
def receipt(student_id):
    data = get_student(student_id)

    if not data:
        return "Student Not Found", 404

    return render_template("receipt.html", data=data)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080,debug=True)
