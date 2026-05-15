from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
import io

def generate_invoice_pdf(data: dict) -> bytes:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4,
                            rightMargin=15*mm, leftMargin=15*mm,
                            topMargin=15*mm, bottomMargin=15*mm)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("<b>TAX INVOICE</b>", styles['Title']))
    elements.append(Spacer(1, 5*mm))

    meta = [["Invoice No:", data.get("invoice_no", ""), "Date:", data.get("date", "")]]
    meta_table = Table(meta, colWidths=[35*mm, 65*mm, 20*mm, 50*mm])
    meta_table.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('BOX', (0,0), (-1,-1), 0.5, colors.black),
        ('INNERGRID', (0,0), (-1,-1), 0.25, colors.grey),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    elements.append(meta_table)
    elements.append(Spacer(1, 5*mm))

    bill_to = data.get("bill_to", {})
    bill_info = f"""<b>Bill To:</b><br/>
    {bill_to.get('name','')}<br/>
    {bill_to.get('address','')}<br/>
    Phone: {bill_to.get('phone','')}<br/>
    Email: {bill_to.get('email','')}"""
    elements.append(Paragraph(bill_info, styles['Normal']))
    elements.append(Spacer(1, 5*mm))

    items_data = [["Particulars", "HSN/SAC", "Amount"]]
    for item in data.get("items", []):
        items_data.append([item["description"], item["hsn"], f"Rs. {item['amount']:,.2f}"])
    items_data.append(["", "Output IGST", f"Rs. {data.get('igst', 0):,.2f}"])
    items_data.append(["", "Total", f"Rs. {data.get('total', 0):,.2f}"])

    items_table = Table(items_data, colWidths=[100*mm, 30*mm, 40*mm])
    items_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#4B0082')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('BOX', (0,0), (-1,-1), 0.5, colors.black),
        ('INNERGRID', (0,0), (-1,-1), 0.25, colors.grey),
        ('ALIGN', (2,0), (2,-1), 'RIGHT'),
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(items_table)
    elements.append(Spacer(1, 5*mm))

    footer_data = [
        ["GSTIN:", data.get("gstin", ""), "Bank:", data.get("bank_name", "")],
        ["PAN:", data.get("pan", ""), "A/C No:", data.get("account_no", "")],
        ["MSME:", data.get("msme", ""), "IFSC:", data.get("ifsc", "")],
    ]
    footer_table = Table(footer_data, colWidths=[20*mm, 70*mm, 20*mm, 60*mm])
    footer_table.setStyle(TableStyle([
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('BOX', (0,0), (-1,-1), 0.5, colors.black),
        ('INNERGRID', (0,0), (-1,-1), 0.25, colors.grey),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    elements.append(footer_table)

    doc.build(elements)
    buffer.seek(0)
    return buffer.read()