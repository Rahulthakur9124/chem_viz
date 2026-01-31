import React from 'react';

function Navbar({ onDownloadReport }) {
  return (
    <nav className="navbar">
      <h2>ChemViz</h2>
      <button onClick={onDownloadReport}>📄 Download PDF Report</button>
    </nav>
  );
}

export default Navbar;
