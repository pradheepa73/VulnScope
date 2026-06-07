from fpdf import FPDF
from datetime import datetime

def generate_pdf(target, ports, headers, risk):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", 'B', 18)

    pdf.cell(200, 10,
             txt="VulnScope Security Report",
             ln=True,
             align='C')

    pdf.ln(10)

    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10,
             txt=f"Target: {target}",
             ln=True)

    pdf.cell(200, 10,
             txt=f"Risk Level: {risk}",
             ln=True)

    pdf.cell(200, 10,
             txt=f"Date: {datetime.now()}",
             ln=True)

    pdf.ln(10)

    pdf.set_font("Arial", 'B', 14)

    pdf.cell(200, 10,
             txt="Open Ports",
             ln=True)

    pdf.set_font("Arial", size=12)

    for port in ports:
        pdf.cell(200, 10,
                 txt=f"Port {port} is OPEN",
                 ln=True)

    pdf.ln(10)

    pdf.set_font("Arial", 'B', 14)

    pdf.cell(200, 10,
             txt="Security Headers",
             ln=True)

    pdf.set_font("Arial", size=12)

    for key, value in headers.items():

        pdf.cell(200, 10,
                 txt=f"{key}: {value}",
                 ln=True)

    pdf.output("scan_report.pdf")