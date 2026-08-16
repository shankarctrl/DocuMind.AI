import React from 'react';
import type { SampleDocSummary } from '../types';
import { FileSearch, Upload, ShieldCheck, Download } from 'lucide-react';

interface HeaderProps {
  samples: SampleDocSummary[];
  selectedSampleId: string;
  onSelectSample: (id: string) => void;
  onOpenUpload: () => void;
  onExportReport: () => void;
  trustScore?: number;
}

export const Header: React.FC<HeaderProps> = ({
  samples,
  selectedSampleId,
  onSelectSample,
  onOpenUpload,
  onExportReport,
  trustScore,
}) => {
  return (
    <header className="app-header">
      <div className="brand-section">
        <div className="brand-logo-icon">
          <FileSearch size={20} />
        </div>
        <div className="brand-titles">
          <h1>
            DocuMind AI
            <span className="brand-tag">Evidence Engine</span>
          </h1>
          <p className="brand-subtitle">Multimodal Intelligence & Web Verification Platform</p>
        </div>
      </div>

      <div className="header-actions">
        <div className="sample-selector">
          <span style={{ color: 'var(--text-muted)' }}>Benchmark:</span>
          <select
            className="sample-dropdown"
            value={selectedSampleId}
            onChange={(e) => onSelectSample(e.target.value)}
          >
            {samples.map((s) => (
              <option key={s.id} value={s.id}>
                {s.title}
              </option>
            ))}
          </select>
        </div>

        <button className="btn btn-secondary btn-sm" onClick={onOpenUpload}>
          <Upload size={14} />
          Upload Doc
        </button>

        <button className="btn btn-primary btn-sm" onClick={onExportReport}>
          <Download size={14} />
          Export Dossier
        </button>

        {trustScore !== undefined && (
          <div
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: '6px',
              padding: '4px 10px',
              borderRadius: 'var(--radius-full)',
              background: trustScore >= 75 ? 'rgba(16, 185, 129, 0.15)' : 'rgba(239, 68, 68, 0.15)',
              border: `1px solid ${trustScore >= 75 ? 'rgba(16, 185, 129, 0.3)' : 'rgba(239, 68, 68, 0.3)'}`,
              color: trustScore >= 75 ? 'var(--status-supported)' : 'var(--status-contradicted)',
              fontSize: '12px',
              fontWeight: 700,
              fontFamily: 'var(--font-mono)',
            }}
          >
            <ShieldCheck size={14} />
            Trust: {trustScore}%
          </div>
        )}
      </div>
    </header>
  );
};
