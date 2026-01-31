from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status
from django.http import HttpResponse
import pandas as pd
import io
from .models import DatasetHistory
from .serializers import DatasetHistorySerializer
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


@api_view(['POST'])
@permission_classes([AllowAny])
def upload_csv(request):
    """
    API 1: CSV Upload and Analysis
    POST /api/upload/
    Accept CSV file and analyze equipment data
    """
    if 'file' not in request.FILES:
        return Response(
            {"error": "No file provided. Please upload a CSV file with key 'file'."},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    csv_file = request.FILES['file']
    
    # Validate file extension
    if not csv_file.name.endswith('.csv'):
        return Response(
            {"error": "File must be a CSV file."},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        # Read CSV file using pandas
        df = pd.read_csv(csv_file)
        
        # Validate required columns
        required_columns = ['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            return Response(
                {"error": f"Missing required columns: {', '.join(missing_columns)}"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Calculate statistics
        total_equipment = len(df)
        avg_flowrate = float(df['Flowrate'].mean())
        avg_pressure = float(df['Pressure'].mean())
        avg_temperature = float(df['Temperature'].mean())
        
        # Calculate type distribution
        type_distribution = df['Type'].value_counts().to_dict()
        
        # Save to DatasetHistory
        dataset_history = DatasetHistory.objects.create(
            name=csv_file.name,
            total_equipment=total_equipment,
            avg_flowrate=avg_flowrate,
            avg_pressure=avg_pressure,
            avg_temperature=avg_temperature
        )
        
        # Keep only last 5 records
        all_records = DatasetHistory.objects.all()
        if all_records.count() > 5:
            # Delete oldest records beyond 5
            records_to_delete = all_records[5:]
            for record in records_to_delete:
                record.delete()
        
        # Return analysis results
        return Response({
            "total": total_equipment,
            "avg_flowrate": round(avg_flowrate, 2),
            "avg_pressure": round(avg_pressure, 2),
            "avg_temperature": round(avg_temperature, 2),
            "type_distribution": type_distribution
        }, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response(
            {"error": f"Error processing CSV file: {str(e)}"},
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET'])
@permission_classes([AllowAny])
def get_history(request):
    """
    API 2: History
    GET /api/history/
    Return last 5 dataset summaries
    """
    histories = DatasetHistory.objects.all()[:5]
    serializer = DatasetHistorySerializer(histories, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def generate_report(request):
    """
    API 3: PDF Report
    GET /api/report/
    Generate PDF with latest dataset summary
    """
    try:
        latest = DatasetHistory.objects.first()
        
        if not latest:
            return Response(
                {"error": "No data available. Please upload a CSV file first."},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Create PDF in memory
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()
        
        # Title
        title = Paragraph("Chemical Equipment Parameter Report", styles['Title'])
        elements.append(title)
        elements.append(Spacer(1, 20))
        
        # Dataset info
        info = Paragraph(f"<b>Dataset:</b> {latest.name}<br/>"
                        f"<b>Uploaded:</b> {latest.uploaded_at.strftime('%Y-%m-%d %H:%M:%S')}<br/>",
                        styles['Normal'])
        elements.append(info)
        elements.append(Spacer(1, 20))
        
        # Summary table
        data = [
            ['Metric', 'Value'],
            ['Total Equipment', str(latest.total_equipment)],
            ['Average Flowrate', f"{latest.avg_flowrate:.2f}"],
            ['Average Pressure', f"{latest.avg_pressure:.2f}"],
            ['Average Temperature', f"{latest.avg_temperature:.2f}"]
        ]
        
        table = Table(data, colWidths=[250, 200])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        elements.append(table)
        
        # Build PDF
        doc.build(elements)
        buffer.seek(0)
        
        # Return PDF response
        response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="equipment_report_{latest.id}.pdf"'
        
        return response
        
    except Exception as e:
        return Response(
            {"error": f"Error generating PDF: {str(e)}"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
