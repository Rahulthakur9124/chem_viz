import React from 'react';

function HistoryTable({ history }) {
  return (
    <div className="history-table">
      <h3>Upload History (Last 5 Datasets)</h3>
      {history.length > 0 ? (
        <table>
          <thead>
            <tr>
              <th>Dataset Name</th>
              <th>Uploaded At</th>
              <th>Total Equipment</th>
              <th>Avg Flowrate</th>
              <th>Avg Pressure</th>
              <th>Avg Temperature</th>
            </tr>
          </thead>
          <tbody>
            {history.map((item) => (
              <tr key={item.id}>
                <td>{item.name}</td>
                <td>{new Date(item.uploaded_at).toLocaleString()}</td>
                <td>{item.total_equipment}</td>
                <td>{item.avg_flowrate.toFixed(2)}</td>
                <td>{item.avg_pressure.toFixed(2)}</td>
                <td>{item.avg_temperature.toFixed(2)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      ) : (
        <p className="no-data">No upload history yet. Upload a CSV file to get started.</p>
      )}
    </div>
  );
}

export default HistoryTable;
