from weasyprint import HTML
import os

def generate_pdf(html):
    
    output_path = "output/reports/ddr_report.pdf"
    
    os.makedirs("output/reports", exist_ok=True)

    HTML(string=html).write_pdf(output_path)

    return output_path