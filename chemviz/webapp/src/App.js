import React, { useState, useEffect } from 'react';
import axios from 'axios';
import Navbar from './components/Navbar';
import CSVUpload from './components/CSVUpload';
import SummaryCards from './components/SummaryCards';
import Charts from './components/Charts';
import HistoryTable from './components/HistoryTable';
import './App.css';

const API_BASE_URL = 'http://localhost:8000/api';

function App() {
  const [summaryData, setSummaryData] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  // Fetch history on component mount
  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/history/`);
      setHistory(response.data);
    } catch (error) {
      console.error('Error fetching history:', error);
    }
  };

  const handleUploadSuccess = (data) => {
    setSummaryData(data);
    fetchHistory(); // Refresh history after upload
  };

  const downloadReport = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/report/`, {
        responseType: 'blob'
      });
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', 'equipment_report.pdf');
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (error) {
      console.error('Error downloading report:', error);
      alert('Error downloading report. Please ensure data has been uploaded.');
    }
  };

  return (
    <div className="App">
      <Navbar onDownloadReport={downloadReport} />
      
      <div className="container">
        <div className="header">
          <h1>Chemical Equipment Parameter Visualizer</h1>
          <p>Upload CSV files to analyze chemical equipment parameters</p>
        </div>

        <CSVUpload onUploadSuccess={handleUploadSuccess} setLoading={setLoading} />

        {loading && <div className="loading">Processing...</div>}

        {summaryData && (
          <>
            <SummaryCards data={summaryData} />
            <Charts data={summaryData} />
          </>
        )}

        <HistoryTable history={history} />
      </div>
    </div>
  );
}

export default App;
