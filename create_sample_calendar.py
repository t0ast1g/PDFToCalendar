"""
Create Sample Academic Calendar PDF

This script creates a sample PDF with a spreadsheet-style academic calendar
that you can use to test the PDF to Calendar application.

Requires: reportlab
Install with: pip install reportlab
"""

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib import colors
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
except ImportError:
    print("This script requires reportlab. Install it with:")
    print("  pip install reportlab")
    exit(1)


def create_sample_calendar():
    """Create a sample academic calendar PDF in spreadsheet format."""
    
    # Create PDF
    filename = "sample_academic_calendar.pdf"
    doc = SimpleDocTemplate(filename, pagesize=letter)
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a73e8'),
        spaceAfter=30,
        alignment=1  # Center
    )
    
    # Title
    title = Paragraph("Academic Calendar 2024-2025", title_style)
    elements.append(title)
    elements.append(Spacer(1, 0.2*inch))
    
    # Fall Semester Table
    fall_title = Paragraph("<b>Fall Semester 2024</b>", styles['Heading2'])
    elements.append(fall_title)
    elements.append(Spacer(1, 0.1*inch))
    
    fall_data = [
        ['Event', 'Date(s)'],
        ['First Day of School', 'September 5, 2024'],
        ['Labor Day - No School', 'September 2, 2024'],
        ['Fall Break', 'October 14-18, 2024'],
        ['Parent-Teacher Conferences', 'November 12, 2024'],
        ['Thanksgiving Break', 'November 27-29, 2024'],
        ['Winter Break Begins', 'December 23, 2024'],
    ]
    
    fall_table = Table(fall_data, colWidths=[4*inch, 2.5*inch])
    fall_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a73e8')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
    ]))
    
    elements.append(fall_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Spring Semester Table
    spring_title = Paragraph("<b>Spring Semester 2025</b>", styles['Heading2'])
    elements.append(spring_title)
    elements.append(Spacer(1, 0.1*inch))
    
    spring_data = [
        ['Event', 'Date(s)'],
        ['Winter Break Ends', 'January 3, 2025'],
        ['First Day of Spring Semester', 'January 8, 2025'],
        ['Martin Luther King Jr. Day', 'January 20, 2025'],
        ['Presidents Day - No School', 'February 17, 2025'],
        ['Spring Break', 'March 10-14, 2025'],
        ['Good Friday - No School', 'April 18, 2025'],
        ['Last Day of School', 'May 23, 2025'],
        ['Memorial Day', 'May 26, 2025'],
    ]
    
    spring_table = Table(spring_data, colWidths=[4*inch, 2.5*inch])
    spring_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a73e8')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
    ]))
    
    elements.append(spring_table)
    
    # Build PDF
    doc.build(elements)
    
    print(f"✓ Created {filename}")
    print(f"\nYou can now test the application with:")
    print(f"  python main.py {filename} --preview-only")


if __name__ == '__main__':
    create_sample_calendar()

