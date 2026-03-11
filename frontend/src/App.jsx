import React from 'react';
import UploadForm from './components/UploadForm';
import './App.css';

function App() {
  return (
    <div className="app-wrapper">
      <header className="header">
        <h1>Sales Insight Automator</h1>
        <p>Upload your sales data to generate an AI-powered executive report delivered directly to your inbox.</p>
      </header>

      <main>
        <UploadForm />
      </main>

      <footer className="footer">
        <p>&copy; {new Date().getFullYear()} Sales Insight Automator | Powered by Groq Llama 3</p>
      </footer>
    </div>
  );
}

export default App;
