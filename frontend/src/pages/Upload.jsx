import { CheckCircle2, Database, Download, UploadCloud } from "lucide-react";
import { useEffect, useState } from "react";
import FileDropZone from "../components/FileDropZone.jsx";
import { getUploads, uploadSalesFile } from "../lib/api.js";

export default function Upload({ token, onUploaded }) {
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploads, setUploads] = useState([]);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function refreshUploads() {
    try {
      const payload = await getUploads(token);
      setUploads(payload);
    } catch {
      setUploads([]);
    }
  }

  useEffect(() => {
    refreshUploads();
  }, []);

  async function handleUpload() {
    if (!selectedFile) return;
    setLoading(true);
    setError("");
    setMessage("");
    try {
      const payload = await uploadSalesFile(token, selectedFile);
      setMessage(payload.message);
      setSelectedFile(null);
      await refreshUploads();
      onUploaded();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page-stack">
      <div className="page-title-row">
        <div>
          <span className="eyebrow">Data Operations</span>
          <h1>Upload Sales Data</h1>
        </div>
        <div className="page-actions">
          <a className="secondary-button compact" download href="/upload_test_sales.csv">
            <Download size={17} />
            Download CSV
          </a>
          <button className="primary-button compact" disabled={!selectedFile || loading} onClick={handleUpload} type="button">
            <UploadCloud size={17} />
            {loading ? "Uploading" : "Upload"}
          </button>
        </div>
      </div>

      <section className="upload-grid">
        <FileDropZone selectedFile={selectedFile} setSelectedFile={setSelectedFile} />
        <div className="quality-panel">
          <div className="quality-icon">
            <Database size={26} />
          </div>
          <h2>Cleaning Pipeline</h2>
          <ul>
            <li>Column standardization</li>
            <li>Null value treatment</li>
            <li>Duplicate detection</li>
            <li>Revenue and profit calculation</li>
            <li>Anomaly flagging</li>
          </ul>
        </div>
      </section>

      {message ? (
        <p className="success-banner">
          <CheckCircle2 size={18} />
          {message}
        </p>
      ) : null}
      {error ? <p className="form-error">{error}</p> : null}

      <section className="table-panel">
        <div className="panel-heading">
          <div>
            <span className="eyebrow">Recent datasets</span>
            <h2>Upload History</h2>
          </div>
        </div>
        <div className="table-wrap">
          <table>
            <thead>
              <tr>
                <th>File</th>
                <th>Rows</th>
                <th>Duplicates</th>
                <th>Nulls Fixed</th>
                <th>Anomalies</th>
                <th>Uploaded</th>
              </tr>
            </thead>
            <tbody>
              {uploads.map((upload) => (
                <tr key={upload.id}>
                  <td>{upload.filename}</td>
                  <td>{upload.cleaned_rows}</td>
                  <td>{upload.duplicates_removed}</td>
                  <td>{upload.nulls_filled}</td>
                  <td>{upload.anomalies_detected}</td>
                  <td>{new Date(upload.created_at).toLocaleDateString()}</td>
                </tr>
              ))}
              {!uploads.length ? (
                <tr>
                  <td colSpan="6">No uploaded datasets yet.</td>
                </tr>
              ) : null}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
