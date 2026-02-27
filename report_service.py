from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime
import csv
from io import StringIO, BytesIO

class ReportGenerator:
    
    def generate_pdf_report(self, ingredients, filename="ingredient_report.pdf"):
        """Generate a professional PDF report of ingredients"""
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        title = Paragraph("Smart Ingredient Analyzer Report", title_style)
        story.append(title)
        
        # Subtitle with date
        subtitle_style = ParagraphStyle(
            'Subtitle',
            parent=styles['Normal'],
            fontSize=12,
            textColor=colors.grey,
            alignment=TA_CENTER,
            spaceAfter=20
        )
        date_str = datetime.now().strftime("%B %d, %Y at %I:%M %p")
        subtitle = Paragraph(f"Generated on {date_str}", subtitle_style)
        story.append(subtitle)
        story.append(Spacer(1, 0.3*inch))
        
        # Summary section
        summary_style = ParagraphStyle(
            'Summary',
            parent=styles['Normal'],
            fontSize=11,
            spaceAfter=20
        )
        summary_text = f"<b>Total Ingredients:</b> {len(ingredients)}<br/>"
        
        # Count by category
        categories = {}
        for ing in ingredients:
            cat = ing.get('category', 'Other')
            categories[cat] = categories.get(cat, 0) + 1
        
        summary_text += f"<b>Categories:</b> {len(categories)}<br/>"
        for cat, count in sorted(categories.items()):
            summary_text += f"&nbsp;&nbsp;• {cat}: {count}<br/>"
        
        summary = Paragraph(summary_text, summary_style)
        story.append(summary)
        story.append(Spacer(1, 0.3*inch))
        
        # Ingredients table
        table_data = [['#', 'Ingredient Name', 'Category', 'Functional Role']]
        
        for idx, ing in enumerate(ingredients, 1):
            table_data.append([
                str(idx),
                ing.get('name', 'N/A'),
                ing.get('category', 'N/A'),
                ing.get('functional_role', 'N/A')
            ])
        
        # Create table
        table = Table(table_data, colWidths=[0.5*inch, 2.5*inch, 1.5*inch, 2*inch])
        table.setStyle(TableStyle([
            # Header style
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#667eea')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            
            # Body style
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ]))
        
        story.append(table)
        
        # Build PDF
        doc.build(story)
        buffer.seek(0)
        return buffer
    
    def generate_csv_report(self, ingredients):
        """Generate a CSV report of ingredients"""
        output = StringIO()
        writer = csv.writer(output)
        
        # Header
        writer.writerow(['ID', 'Ingredient Name', 'Category', 'Functional Role', 'Description'])
        
        # Data
        for idx, ing in enumerate(ingredients, 1):
            writer.writerow([
                idx,
                ing.get('name', 'N/A'),
                ing.get('category', 'N/A'),
                ing.get('functional_role', 'N/A'),
                ing.get('description', 'N/A')
            ])
        
        output.seek(0)
        return output.getvalue()
    
    def generate_category_report(self, ingredients):
        """Generate a category-wise breakdown report"""
        categories = {}
        
        for ing in ingredients:
            cat = ing.get('category', 'Other')
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(ing)
        
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        title = Paragraph("Ingredient Analysis by Category", title_style)
        story.append(title)
        story.append(Spacer(1, 0.3*inch))
        
        # For each category
        for category, items in sorted(categories.items()):
            # Category header
            cat_style = ParagraphStyle(
                'CategoryHeader',
                parent=styles['Heading2'],
                fontSize=16,
                textColor=colors.HexColor('#764ba2'),
                spaceAfter=10
            )
            cat_header = Paragraph(f"{category} ({len(items)} items)", cat_style)
            story.append(cat_header)
            
            # Ingredients in this category
            for ing in items:
                ing_style = ParagraphStyle(
                    'IngredientItem',
                    parent=styles['Normal'],
                    fontSize=10,
                    leftIndent=20,
                    spaceAfter=5
                )
                ing_text = f"<b>{ing.get('name', 'N/A')}</b> - {ing.get('functional_role', 'N/A')}"
                story.append(Paragraph(ing_text, ing_style))
            
            story.append(Spacer(1, 0.2*inch))
        
        doc.build(story)
        buffer.seek(0)
        return buffer

# Initialize report generator
report_generator = ReportGenerator()