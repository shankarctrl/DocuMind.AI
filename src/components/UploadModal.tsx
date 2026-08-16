import React, { useState, useRef } from 'react';
import { X, UploadCloud, FileType, CheckCircle } from 'lucide-react';

interface UploadModalProps {
  isOpen: boolean;
  onClose: () => void;
  onUpload: (file: File) => Promise<void>;
  isLoading: boolean;
}

export const UploadModal: React.FC<UploadModalProps> = ({
  isOpen,
  onClose,
  onUpload,
  isLoading,
}) => {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [dragOver, setDragOver] = useState(false);
  const fileInputRef = useRef<HTMLInputElement>(null);

  if (!isOpen) return null;

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setSelectedFile(e.target.files[0]);
    }
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setDragOver(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      setSelectedFile(e.dataTransfer.files[0]);
    }
  };

  const handleStartUpload = async () => {
    if (!selectedFile) return;
    await onUpload(selectedFile);
    setSelectedFile(null);
    onClose();
  };

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <h3 className="modal-title">Upload Document for Verification</h3>
          <button className="btn btn-ghost btn-sm" onClick={onClose}>
            <X size={16} />
          </button>
        </div>

        <div className="modal-body">
          <div
            className={`upload-dropzone ${dragOver ? 'dragover' : ''}`}
            onDragOver={(e) => {
              e.preventDefault();
              setDragOver(true);
            }}
            onDragLeave={() => setDragOver(false)}
            onDrop={handleDrop}
            onClick={() => fileInputRef.current?.click()}
          >
            <input
              type="file"
              ref={fileInputRef}
              style={{ display: 'none' }}
              accept=".pdf,.txt,.json,.png,.jpg,.jpeg"
              onChange={handleFileChange}
            />

            <UploadCloud size={40} color="var(--color-primary)" />
            <h4 style={{ fontSize: '14px', fontWeight: 600 }}>
              {selectedFile ? selectedFile.name : 'Choose a file or drag & drop here'}
            </h4>
            <p style={{ fontSize: '12px', color: 'var(--text-muted)' }}>
              Supports PDF, Commercial Invoices, Resumes, Scanned Text, Annual Reports (up to 25MB)
            </p>
          </div>

          {selectedFile && (
            <div
              style={{
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'space-between',
                padding: '12px 16px',
                background: 'var(--bg-surface-elevated)',
                borderRadius: 'var(--radius-md)',
                border: '1px solid var(--border-subtle)',
              }}
            >
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <FileType size={16} color="var(--color-primary)" />
                <span style={{ fontSize: '13px', fontWeight: 600 }}>{selectedFile.name}</span>
                <span style={{ fontSize: '11px', color: 'var(--text-muted)' }}>
                  ({Math.round(selectedFile.size / 1024)} KB)
                </span>
              </div>
              <CheckCircle size={16} color="var(--status-supported)" />
            </div>
          )}

          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
            <button className="btn btn-secondary" onClick={onClose} disabled={isLoading}>
              Cancel
            </button>
            <button
              className="btn btn-primary"
              onClick={handleStartUpload}
              disabled={!selectedFile || isLoading}
            >
              {isLoading ? 'Processing OCR & Claims...' : 'Ingest & Verify'}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
