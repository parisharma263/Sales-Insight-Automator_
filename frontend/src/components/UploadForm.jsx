import React, { useState } from 'react';
import axios from 'axios';

const UploadForm = () => {
  const [file, setFile] = useState(null);
  const [email, setEmail] = useState('');
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState({ type: '', text: '' });

  const handleFile = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      setFile(selectedFile);
      setMessage({ type: '', text: '' });
    }
  };

  const handleSumbit = async (e) => {
    e.preventDefault();
    if (!file || !email) {
      setMessage({ type: 'error', text: 'Select a file and enter a recipient email' });
      return;
    }

    setLoading(true);
    setMessage({ type: '', text: '' });

    const formData = new FormData();
    formData.append('file', file);
    formData.append('email', email);

    try {
      const { data } = await axios.post('http://localhost:8000/api/v1/upload-sales-data', formData);

      if (data.email_sent) {
        setMessage({ type: 'success', text: 'Success! Your insight report has been sent.' });
        setFile(null);
        setEmail('');
        document.getElementById('file-input').value = '';
      } else {
        setMessage({ type: 'error', text: 'File processed, but the email failed to send.' });
      }
    } catch (err) {
      const detail = err.response?.data?.detail || 'An unexpected error occurred.';
      setMessage({ type: 'error', text: detail });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="form-container">
      <form onSubmit={handleSumbit}>
        <div className="form-group">
          <label className="label">Sales Report</label>
          <div
            className={`file-drop ${file ? 'has-file' : ''}`}
            onClick={() => document.getElementById('file-input').click()}
          >
            <p>{file ? file.name : 'Upload .csv or .xlsx'}</p>
          </div>
          <input
            id="file-input"
            type="file"
            accept=".csv, .xlsx"
            onChange={handleFile}
            style={{ display: 'none' }}
          />
        </div>

        <div className="form-group">
          <label className="label">Recipient Email</label>
          <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            className="input-text"
            placeholder="e.g. manager@corp.com"
            required
          />
        </div>

        <button type="submit" className="btn-primary" disabled={loading}>
          {loading ? 'Processing...' : 'Generate and Send Report'}
        </button>

        {message.text && (
          <div className={`message ${message.type}`}>
            {message.text}
          </div>
        )}
      </form>
    </div>
  );
};

export default UploadForm;
