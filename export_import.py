"""
Data export and import functionality
"""
import streamlit as st
import pandas as pd
import json
from datetime import datetime
from io import BytesIO
import base64
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT

def export_to_csv(mood_history):
    """Export mood history to CSV format"""
    if not mood_history:
        return None
    
    df = pd.DataFrame(mood_history)
    # Ensure all columns are present
    columns = ['timestamp', 'user_text', 'sentiment', 'warmth_score', 'keywords', 'message']
    for col in columns:
        if col not in df.columns:
            df[col] = ''
    
    # Convert keywords list to string
    if 'keywords' in df.columns:
        df['keywords'] = df['keywords'].apply(lambda x: ', '.join(x) if isinstance(x, list) else str(x))
    
    # Select and reorder columns
    df = df[columns]
    
    return df.to_csv(index=False)

def export_to_json(mood_history, user_stats):
    """Export mood history and user stats to JSON format"""
    export_data = {
        'export_date': datetime.now().isoformat(),
        'mood_history': mood_history,
        'user_stats': user_stats
    }
    return json.dumps(export_data, indent=2, default=str)

def generate_pdf_report(mood_history, user_stats):
    """Generate a PDF summary report"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    story = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#667eea'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#764ba2'),
        spaceAfter=12,
        spaceBefore=12
    )
    
    # Title
    story.append(Paragraph("Student Sentiment GPT - Summary Report", title_style))
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal']))
    story.append(Spacer(1, 0.3*inch))
    
    # User Stats Section
    story.append(Paragraph("User Statistics", heading_style))
    
    stats_data = [
        ['Metric', 'Value'],
        ['Total Entries', str(user_stats.get('total_entries', 0))],
        ['Total XP', str(user_stats.get('total_xp', 0))],
        ['Current Level', str(user_stats.get('level', 1))],
        ['Current Streak', f"{user_stats.get('current_streak', 0)} days"],
        ['Best Streak', f"{user_stats.get('best_streak', 0)} days"],
        ['Badges Earned', str(len(user_stats.get('badges', [])))],
    ]
    
    stats_table = Table(stats_data, colWidths=[3*inch, 3*inch])
    stats_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#667eea')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(stats_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Mood History Summary
    if mood_history:
        story.append(Paragraph("Mood History Summary", heading_style))
        
        df = pd.DataFrame(mood_history)
        sentiment_counts = df['sentiment'].value_counts().to_dict()
        avg_warmth = df['warmth_score'].mean() if 'warmth_score' in df.columns else 0
        
        summary_data = [
            ['Metric', 'Value'],
            ['Average Warmth Score', f"{avg_warmth:.1f}/100"],
        ]
        
        for sentiment, count in sentiment_counts.items():
            summary_data.append([f"{sentiment.title()} Entries", str(count)])
        
        summary_table = Table(summary_data, colWidths=[3*inch, 3*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#764ba2')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lavender),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(summary_table)
        story.append(Spacer(1, 0.3*inch))
        
        # Recent Entries
        story.append(Paragraph("Recent Entries (Last 5)", heading_style))
        
        recent_entries = mood_history[-5:] if len(mood_history) > 5 else mood_history
        for entry in reversed(recent_entries):
            try:
                timestamp = datetime.fromisoformat(entry.get('timestamp', ''))
                formatted_time = timestamp.strftime('%Y-%m-%d %H:%M:%S')
            except:
                formatted_time = entry.get('timestamp', 'N/A')
            
            story.append(Paragraph(f"<b>{formatted_time}</b>", styles['Normal']))
            story.append(Paragraph(f"Sentiment: {entry.get('sentiment', 'N/A').title()}", styles['Normal']))
            story.append(Paragraph(f"Warmth Score: {entry.get('warmth_score', 0)}/100", styles['Normal']))
            story.append(Paragraph(f"Message: {entry.get('message', 'N/A')}", styles['Normal']))
            story.append(Spacer(1, 0.1*inch))
    
    # Build PDF
    doc.build(story)
    buffer.seek(0)
    return buffer

def import_from_json(json_data):
    """Import mood history and user stats from JSON format"""
    try:
        data = json.loads(json_data)
        
        mood_history = data.get('mood_history', [])
        user_stats = data.get('user_stats', {})
        
        return mood_history, user_stats, None
    except json.JSONDecodeError as e:
        return None, None, f"Invalid JSON format: {str(e)}"
    except Exception as e:
        return None, None, f"Error importing data: {str(e)}"

def get_download_link(data, filename, file_type="csv"):
    """Generate a download link for the data"""
    if data is None:
        return None
    
    b64 = base64.b64encode(data.encode() if isinstance(data, str) else data.getvalue()).decode()
    href = f'<a href="data:application/{file_type};base64,{b64}" download="{filename}">Download {filename}</a>'
    return href

