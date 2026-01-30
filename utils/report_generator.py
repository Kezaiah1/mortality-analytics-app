"""
Report generation utility for PDF export
"""
import streamlit as st
import pandas as pd
from datetime import datetime
from io import BytesIO
import base64

try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib import colors
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False

def generate_pdf_report(title, sections, filename=None):
    """Generate a PDF report with multiple sections"""
    if not REPORTLAB_AVAILABLE:
        st.error("PDF generation requires reportlab. Install with: pip install reportlab")
        return None
    
    if filename is None:
        filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1E3A8A'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#1E3A8A'),
        spaceAfter=12
    )
    
    # Title
    elements.append(Paragraph(title, title_style))
    elements.append(Spacer(1, 0.2*inch))
    
    # Date
    date_text = f"Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}"
    elements.append(Paragraph(date_text, styles['Normal']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Sections
    for i, section in enumerate(sections):
        if i > 0:
            elements.append(PageBreak())
        
        # Section title
        elements.append(Paragraph(section.get('title', ''), heading_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Section content
        content = section.get('content', '')
        if isinstance(content, str):
            elements.append(Paragraph(content, styles['Normal']))
        elif isinstance(content, pd.DataFrame):
            # Convert DataFrame to table
            table_data = [list(content.columns)]
            for row in content.head(50).values:  # Limit to 50 rows
                table_data.append([str(cell) for cell in row])
            
            table = Table(table_data)
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('FONTSIZE', (0, 1), (-1, -1), 8),
            ]))
            elements.append(table)
        
        elements.append(Spacer(1, 0.3*inch))
    
    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    
    return buffer.getvalue()

def create_performance_report(metrics_dict, model_comparison=None):
    """Create a model performance report"""
    sections = [
        {
            'title': 'Executive Summary',
            'content': 'This report presents the performance metrics of mortality prediction models trained on Greater Accra mortality data.'
        },
        {
            'title': 'Model Performance Metrics',
            'content': pd.DataFrame(metrics_dict).T
        }
    ]
    
    if model_comparison:
        sections.append({
            'title': 'Model Comparison',
            'content': model_comparison
        })
    
    return generate_pdf_report(
        'Mortality Prediction Model Performance Report',
        sections
    )

def create_forecast_report(forecast_df, historical_data=None):
    """Create a forecasting report"""
    sections = [
        {
            'title': 'Forecasting Summary',
            'content': f'This report contains mortality forecasts for {len(forecast_df)} scenarios.'
        },
        {
            'title': 'Forecast Results',
            'content': forecast_df
        }
    ]
    
    if historical_data is not None:
        sections.append({
            'title': 'Historical Context',
            'content': historical_data
        })
    
    return generate_pdf_report(
        'Mortality Forecasting Report',
        sections
    )

def download_pdf_button(pdf_data, button_text="📄 Download PDF Report", filename="report.pdf"):
    """Render a download button for PDF"""
    if pdf_data:
        st.download_button(
            label=button_text,
            data=pdf_data,
            file_name=filename,
            mime="application/pdf",
            use_container_width=True
        )
    else:
        st.warning("PDF generation failed. Please check the requirements.")
