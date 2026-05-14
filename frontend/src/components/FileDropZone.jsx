import { FileSpreadsheet, UploadCloud } from "lucide-react";
import { useCallback, useState } from "react";

export default function FileDropZone({ selectedFile, setSelectedFile }) {
  const [isDragging, setIsDragging] = useState(false);

  const handleDrop = useCallback(
    (event) => {
      event.preventDefault();
      setIsDragging(false);
      const file = event.dataTransfer.files?.[0];
      if (file) {
        setSelectedFile(file);
      }
    },
    [setSelectedFile]
  );

  return (
    <label
      className={`drop-zone ${isDragging ? "dragging" : ""}`}
      onDragOver={(event) => {
        event.preventDefault();
        setIsDragging(true);
      }}
      onDragLeave={() => setIsDragging(false)}
      onDrop={handleDrop}
    >
      <input
        accept=".csv,.xlsx,.xls"
        onChange={(event) => setSelectedFile(event.target.files?.[0] || null)}
        type="file"
      />
      <span className="drop-icon">{selectedFile ? <FileSpreadsheet size={30} /> : <UploadCloud size={30} />}</span>
      <strong>{selectedFile ? selectedFile.name : "Drop CSV or Excel file"}</strong>
      <small>{selectedFile ? `${Math.round(selectedFile.size / 1024)} KB selected` : "CSV, XLSX, or XLS"}</small>
    </label>
  );
}

