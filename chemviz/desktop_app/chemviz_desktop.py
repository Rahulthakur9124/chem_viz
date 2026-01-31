import sys
import requests
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QFileDialog, 
                             QTableWidget, QTableWidgetItem, QMessageBox, QGroupBox)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

API_BASE_URL = 'http://localhost:8000/api'


class ChemVizDesktopApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('ChemViz - Chemical Equipment Parameter Visualizer')
        self.setGeometry(100, 100, 1200, 800)
        
        # Initialize data
        self.current_data = None
        
        # Create main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout()
        main_widget.setLayout(main_layout)
        
        # Title
        title_label = QLabel('Chemical Equipment Parameter Visualizer')
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet('font-size: 24px; font-weight: bold; padding: 10px;')
        main_layout.addWidget(title_label)
        
        # Upload section
        upload_layout = QHBoxLayout()
        self.upload_btn = QPushButton('📁 Upload CSV File')
        self.upload_btn.clicked.connect(self.upload_csv)
        self.upload_btn.setStyleSheet('padding: 10px; font-size: 14px;')
        upload_layout.addWidget(self.upload_btn)
        
        self.download_report_btn = QPushButton('📄 Download PDF Report')
        self.download_report_btn.clicked.connect(self.download_report)
        self.download_report_btn.setStyleSheet('padding: 10px; font-size: 14px;')
        upload_layout.addWidget(self.download_report_btn)
        
        main_layout.addLayout(upload_layout)
        
        # Summary section
        summary_group = QGroupBox('Summary Statistics')
        summary_layout = QHBoxLayout()
        
        self.total_label = self.create_stat_label('Total Equipment', '0')
        self.flowrate_label = self.create_stat_label('Avg Flowrate', '0.00')
        self.pressure_label = self.create_stat_label('Avg Pressure', '0.00')
        self.temperature_label = self.create_stat_label('Avg Temperature', '0.00')
        
        summary_layout.addWidget(self.total_label)
        summary_layout.addWidget(self.flowrate_label)
        summary_layout.addWidget(self.pressure_label)
        summary_layout.addWidget(self.temperature_label)
        
        summary_group.setLayout(summary_layout)
        main_layout.addWidget(summary_group)
        
        # Chart section
        chart_group = QGroupBox('Equipment Type Distribution')
        chart_layout = QVBoxLayout()
        
        self.figure = Figure(figsize=(8, 4))
        self.canvas = FigureCanvas(self.figure)
        chart_layout.addWidget(self.canvas)
        
        chart_group.setLayout(chart_layout)
        main_layout.addWidget(chart_group)
        
        # History table section
        history_group = QGroupBox('Upload History (Last 5 Datasets)')
        history_layout = QVBoxLayout()
        
        self.history_table = QTableWidget()
        self.history_table.setColumnCount(6)
        self.history_table.setHorizontalHeaderLabels([
            'Dataset Name', 'Uploaded At', 'Total Equipment', 
            'Avg Flowrate', 'Avg Pressure', 'Avg Temperature'
        ])
        self.history_table.horizontalHeader().setStretchLastSection(True)
        history_layout.addWidget(self.history_table)
        
        history_group.setLayout(history_layout)
        main_layout.addWidget(history_group)
        
        # Load initial history
        self.load_history()
    
    def create_stat_label(self, title, value):
        """Create a styled label for statistics"""
        container = QWidget()
        layout = QVBoxLayout()
        
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet('font-size: 12px; color: #7f8c8d;')
        
        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)
        value_label.setStyleSheet('font-size: 24px; font-weight: bold; color: #2c3e50;')
        value_label.setObjectName('value_label')
        
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        container.setLayout(layout)
        
        return container
    
    def update_stat_label(self, label_widget, value):
        """Update the value in a stat label"""
        value_label = label_widget.findChild(QLabel, 'value_label')
        if value_label:
            value_label.setText(str(value))
    
    def upload_csv(self):
        """Handle CSV file upload"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, 'Open CSV File', '', 'CSV Files (*.csv)'
        )
        
        if file_path:
            try:
                with open(file_path, 'rb') as f:
                    files = {'file': f}
                    response = requests.post(f'{API_BASE_URL}/upload/', files=files)
                    
                if response.status_code == 201:
                    data = response.json()
                    self.current_data = data
                    self.update_ui(data)
                    self.load_history()
                    QMessageBox.information(self, 'Success', 'CSV file uploaded and analyzed successfully!')
                else:
                    error_msg = response.json().get('error', 'Unknown error')
                    QMessageBox.critical(self, 'Error', f'Error uploading file: {error_msg}')
                    
            except Exception as e:
                QMessageBox.critical(self, 'Error', f'Error uploading file: {str(e)}')
    
    def update_ui(self, data):
        """Update UI with analysis results"""
        # Update summary labels
        self.update_stat_label(self.total_label, data['total'])
        self.update_stat_label(self.flowrate_label, data['avg_flowrate'])
        self.update_stat_label(self.pressure_label, data['avg_pressure'])
        self.update_stat_label(self.temperature_label, data['avg_temperature'])
        
        # Update chart
        self.plot_distribution(data['type_distribution'])
    
    def plot_distribution(self, type_distribution):
        """Plot equipment type distribution"""
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        types = list(type_distribution.keys())
        counts = list(type_distribution.values())
        
        colors = ['#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF', '#FF9F40']
        
        bars = ax.bar(types, counts, color=colors[:len(types)])
        ax.set_xlabel('Equipment Type')
        ax.set_ylabel('Count')
        ax.set_title('Equipment Type Distribution')
        ax.grid(axis='y', alpha=0.3)
        
        # Rotate x-axis labels if there are many types
        if len(types) > 3:
            ax.tick_params(axis='x', rotation=45)
        
        self.figure.tight_layout()
        self.canvas.draw()
    
    def load_history(self):
        """Load upload history"""
        try:
            response = requests.get(f'{API_BASE_URL}/history/')
            
            if response.status_code == 200:
                history = response.json()
                self.populate_history_table(history)
                
        except Exception as e:
            print(f'Error loading history: {str(e)}')
    
    def populate_history_table(self, history):
        """Populate history table with data"""
        self.history_table.setRowCount(len(history))
        
        for row, item in enumerate(history):
            self.history_table.setItem(row, 0, QTableWidgetItem(item['name']))
            self.history_table.setItem(row, 1, QTableWidgetItem(item['uploaded_at']))
            self.history_table.setItem(row, 2, QTableWidgetItem(str(item['total_equipment'])))
            self.history_table.setItem(row, 3, QTableWidgetItem(f"{item['avg_flowrate']:.2f}"))
            self.history_table.setItem(row, 4, QTableWidgetItem(f"{item['avg_pressure']:.2f}"))
            self.history_table.setItem(row, 5, QTableWidgetItem(f"{item['avg_temperature']:.2f}"))
    
    def download_report(self):
        """Download PDF report"""
        try:
            response = requests.get(f'{API_BASE_URL}/report/', stream=True)
            
            if response.status_code == 200:
                file_path, _ = QFileDialog.getSaveFileName(
                    self, 'Save PDF Report', 'equipment_report.pdf', 'PDF Files (*.pdf)'
                )
                
                if file_path:
                    with open(file_path, 'wb') as f:
                        f.write(response.content)
                    QMessageBox.information(self, 'Success', 'PDF report downloaded successfully!')
            else:
                QMessageBox.critical(self, 'Error', 'No data available. Please upload a CSV file first.')
                
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Error downloading report: {str(e)}')


def main():
    app = QApplication(sys.argv)
    window = ChemVizDesktopApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
