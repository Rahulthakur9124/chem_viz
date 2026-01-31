# ChemViz - Chemical Equipment Parameter Visualizer

A full-stack hybrid data analytics application for visualizing and analyzing chemical equipment parameters. This project consists of three integrated components:

1. **Django REST API Backend** - The main data processing and API server
2. **React.js Web Frontend** - Interactive web interface with Chart.js visualizations
3. **PyQt5 Desktop Application** - Native desktop client with Matplotlib charts

All frontends consume the same Django REST APIs for a unified data experience.

---

## 🚀 Features

- **CSV Upload & Analysis**: Upload chemical equipment data and get instant statistical analysis
- **Real-time Visualizations**: Interactive bar charts showing equipment type distribution
- **Summary Statistics**: View total equipment count and average parameters (flowrate, pressure, temperature)
- **Upload History**: Track the last 5 dataset uploads with full statistics
- **PDF Report Generation**: Generate professional PDF reports with ReportLab
- **Hybrid Architecture**: Use either web browser or desktop application
- **RESTful API**: Clean API design for easy integration

---

## 📁 Project Structure

```
chemviz/
├── backend/               # Django REST API Backend
│   ├── chemviz/          # Django project settings
│   ├── analyzer/         # Main app with models, views, serializers
│   ├── manage.py
│   └── requirements.txt
├── webapp/               # React.js Web Frontend
│   ├── public/
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
├── desktop_app/          # PyQt5 Desktop Application
│   ├── chemviz_desktop.py
│   └── requirements.txt
├── sample_data.csv       # Sample CSV file for testing
└── README.md
```

---

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher (for React frontend)
- pip and npm

---

## 📦 Part 1: Django Backend Setup

### 1. Navigate to backend directory

```bash
cd chemviz/backend
```

### 2. Create virtual environment (recommended)

```bash
python -m venv venv
```

### 3. Activate virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create superuser (optional, for admin panel)

```bash
python manage.py createsuperuser
```

### 7. Start Django development server

```bash
python manage.py runserver
```

The backend API will be available at: **http://localhost:8000**

### API Endpoints

- **POST** `/api/upload/` - Upload and analyze CSV file
- **GET** `/api/history/` - Get last 5 dataset summaries
- **GET** `/api/report/` - Download PDF report of latest dataset

---

## 🌐 Part 2: React Web Frontend Setup

### 1. Open a new terminal and navigate to webapp directory

```bash
cd chemviz/webapp
```

### 2. Install dependencies

```bash
npm install
```

### 3. Start React development server

```bash
npm start
```

The web application will automatically open at: **http://localhost:3000**

### Web Features

- Upload CSV files via drag-and-drop interface
- View summary cards with key statistics
- Interactive Chart.js bar chart for type distribution
- History table showing last 5 uploads
- Download PDF reports

---

## 🖥️ Part 3: PyQt5 Desktop Application Setup

### 1. Open a new terminal and navigate to desktop_app directory

```bash
cd chemviz/desktop_app
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the desktop application

```bash
python chemviz_desktop.py
```

### Desktop Features

- Native desktop interface
- Upload CSV files via file dialog
- Summary statistics display
- Matplotlib bar chart for type distribution
- History table with last 5 uploads
- Download PDF reports

---

## 📊 Sample Data Format

Your CSV file should have the following columns:

| Equipment Name | Type      | Flowrate | Pressure | Temperature |
|---------------|-----------|----------|----------|-------------|
| Pump-A1       | Pump      | 150.5    | 45.2     | 85.0        |
| Reactor-B2    | Reactor   | 200.3    | 120.5    | 350.0       |
| Valve-C3      | Valve     | 75.8     | 30.1     | 65.5        |
| Heat-Ex-D4    | HeatEx    | 180.2    | 55.0     | 200.0       |
| Compressor-E5 | Compressor| 300.0    | 200.0    | 150.0       |

A sample CSV file (`sample_data.csv`) is included in the project root for testing.

---

## 🔧 Configuration

### Backend Configuration

Edit `backend/chemviz/settings.py` to configure:

- Database settings (default: SQLite)
- CORS settings (currently allows all origins)
- REST Framework authentication

### Frontend Configuration

Both frontends are configured to connect to `http://localhost:8000/api` by default.

To change the API URL:

**React Web App:** Edit `API_BASE_URL` in `webapp/src/App.js` and `webapp/src/components/CSVUpload.js`

**PyQt5 Desktop:** Edit `API_BASE_URL` in `desktop_app/chemviz_desktop.py`

---

## 🧪 Testing the Application

### 1. Start the Backend

```bash
cd chemviz/backend
python manage.py runserver
```

### 2. Choose Your Frontend

**Option A: Web Frontend**
```bash
cd chemviz/webapp
npm start
```

**Option B: Desktop Application**
```bash
cd chemviz/desktop_app
python chemviz_desktop.py
```

### 3. Upload Sample Data

Use the provided `sample_data.csv` file to test the application:

1. Click "Upload CSV File" button
2. Select `sample_data.csv`
3. Click "Upload and Analyze"
4. View the statistics and charts
5. Check the history table
6. Download a PDF report

---

## 🏗️ Technical Stack

### Backend
- **Django 4.2+** - Web framework
- **Django REST Framework** - API development
- **Pandas** - Data analysis
- **ReportLab** - PDF generation
- **SQLite** - Database (default)

### Web Frontend
- **React 18** - UI library
- **Axios** - HTTP client
- **Chart.js** - Data visualization
- **React-ChartJS-2** - React wrapper for Chart.js

### Desktop Frontend
- **PyQt5** - Desktop GUI framework
- **Requests** - HTTP client
- **Matplotlib** - Data visualization

---

## 📝 API Documentation

### 1. Upload CSV

**Endpoint:** `POST /api/upload/`

**Request:**
- Content-Type: `multipart/form-data`
- Body: `file` (CSV file)

**Response:**
```json
{
  "total": 10,
  "avg_flowrate": 175.5,
  "avg_pressure": 85.3,
  "avg_temperature": 120.5,
  "type_distribution": {
    "Pump": 3,
    "Reactor": 2,
    "Valve": 5
  }
}
```

### 2. Get History

**Endpoint:** `GET /api/history/`

**Response:**
```json
[
  {
    "id": 1,
    "name": "equipment_data.csv",
    "uploaded_at": "2026-01-31T10:30:00Z",
    "total_equipment": 10,
    "avg_flowrate": 175.5,
    "avg_pressure": 85.3,
    "avg_temperature": 120.5
  }
]
```

### 3. Generate PDF Report

**Endpoint:** `GET /api/report/`

**Response:** PDF file download

---

## 🔐 Authentication

Basic authentication is configured but currently set to `AllowAny` for development. For production:

1. Remove `@permission_classes([AllowAny])` decorators
2. Implement proper authentication (Token, JWT, etc.)
3. Update frontend to send authentication headers

---

## 🐛 Troubleshooting

### Backend Issues

**Problem:** Module not found errors
**Solution:** Ensure virtual environment is activated and dependencies are installed

**Problem:** Database errors
**Solution:** Run migrations: `python manage.py migrate`

### Frontend Issues

**Problem:** CORS errors
**Solution:** Ensure django-cors-headers is installed and configured in settings.py

**Problem:** Connection refused
**Solution:** Verify backend is running on http://localhost:8000

### Desktop App Issues

**Problem:** PyQt5 installation fails
**Solution:** On some systems, you may need to install system dependencies first

---

## 📈 Future Enhancements

- [ ] User authentication and authorization
- [ ] Multiple file upload support
- [ ] Export data to Excel
- [ ] Advanced filtering and search
- [ ] Real-time data updates with WebSockets
- [ ] Docker containerization
- [ ] Cloud deployment instructions

---

## 📄 License

This project is developed for educational purposes as part of the FOSEE internship screening project.

---

## 👨‍💻 Development

### Backend Development

```bash
cd chemviz/backend
python manage.py runserver
```

Visit admin panel: http://localhost:8000/admin

### Frontend Development

**React:**
```bash
cd chemviz/webapp
npm start
```

**PyQt5:**
```bash
cd chemviz/desktop_app
python chemviz_desktop.py
```

---

## 🤝 Contributing

This is a screening project, but suggestions for improvements are welcome!

---

## 📞 Support

For issues or questions about the project setup, please refer to the official documentation:

- Django: https://docs.djangoproject.com/
- React: https://react.dev/
- PyQt5: https://www.riverbankcomputing.com/static/Docs/PyQt5/

---

## ✅ Checklist for Running the Project

- [ ] Python 3.8+ installed
- [ ] Node.js 14+ installed
- [ ] Backend virtual environment created and activated
- [ ] Backend dependencies installed (`pip install -r requirements.txt`)
- [ ] Database migrations completed
- [ ] Backend server running on port 8000
- [ ] Web frontend dependencies installed (`npm install`)
- [ ] Web frontend running on port 3000 (optional)
- [ ] Desktop app dependencies installed (optional)
- [ ] Sample CSV file ready for testing

---

**Enjoy using ChemViz! 🎉**
