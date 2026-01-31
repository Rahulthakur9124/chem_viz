import React from 'react';

function SummaryCards({ data }) {
  return (
    <div className="summary-cards">
      <div className="summary-card">
        <h4>Total Equipment</h4>
        <p>{data.total}</p>
      </div>
      <div className="summary-card">
        <h4>Avg Flowrate</h4>
        <p>{data.avg_flowrate}</p>
      </div>
      <div className="summary-card">
        <h4>Avg Pressure</h4>
        <p>{data.avg_pressure}</p>
      </div>
      <div className="summary-card">
        <h4>Avg Temperature</h4>
        <p>{data.avg_temperature}</p>
      </div>
    </div>
  );
}

export default SummaryCards;
