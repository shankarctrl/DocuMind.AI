import React, { useState } from 'react';
import type { DocumentData, Claim } from '../types';
import { FileText, Table, Calendar, Layers, Hash } from 'lucide-react';

interface DocumentViewerProps {
  document: DocumentData | null;
  selectedClaim: Claim | null;
  onSelectClaim: (claim: Claim) => void;
  claims: Claim[];
}

export const DocumentViewer: React.FC<DocumentViewerProps> = ({
  document,
  selectedClaim,
  onSelectClaim,
  claims,
}) => {
  const [activeTab, setActiveTab] = useState<'text' | 'tables' | 'meta'>('text');
  const [currentPageIndex, setCurrentPageIndex] = useState<number>(0);

  if (!document) {
    return (
      <div className="panel" style={{ alignItems: 'center', justifyContent: 'center', color: 'var(--text-muted)' }}>
        <FileText size={36} style={{ opacity: 0.4, marginBottom: '12px' }} />
        <p>No document selected</p>
      </div>
    );
  }

  const currentPage = document.pages[currentPageIndex] || document.pages[0];

  const renderHighlightedText = (text: string) => {
    if (!text) return 'No text content available.';

    return (
      <div>
        {text.split('\n\n').map((paragraph, pIdx) => {
          const matchedClaim = claims.find(
            (c) => c.page_number === (currentPage?.page_number || 1) && paragraph.toLowerCase().includes(c.text.substring(0, 30).toLowerCase())
          );

          if (matchedClaim) {
            const isSelected = selectedClaim?.claim_id === matchedClaim.claim_id;
            return (
              <p
                key={pIdx}
                style={{ marginBottom: '14px', position: 'relative' }}
                onClick={() => onSelectClaim(matchedClaim)}
              >
                <span className={`highlighted-claim-span ${isSelected ? 'active' : ''}`}>
                  {paragraph}
                </span>
              </p>
            );
          }

          return (
            <p key={pIdx} style={{ marginBottom: '14px' }}>
              {paragraph}
            </p>
          );
        })}
      </div>
    );
  };

  return (
    <div className="panel">
      <div className="panel-header">
        <div className="panel-title-group">
          <FileText size={16} color="var(--color-primary)" />
          <span className="panel-title">Document Inspector</span>
        </div>
        <div style={{ display: 'flex', gap: '4px' }}>
          <button
            className={`btn btn-sm ${activeTab === 'text' ? 'btn-primary' : 'btn-ghost'}`}
            onClick={() => setActiveTab('text')}
          >
            <FileText size={12} />
            Text
          </button>
          <button
            className={`btn btn-sm ${activeTab === 'tables' ? 'btn-primary' : 'btn-ghost'}`}
            onClick={() => setActiveTab('tables')}
          >
            <Table size={12} />
            Tables
          </button>
        </div>
      </div>

      <div className="panel-body">
        <div className="doc-meta-card">
          <div className="doc-meta-header">
            <h3 style={{ fontSize: '13px', fontWeight: 700, color: 'var(--text-primary)' }}>
              {document.title}
            </h3>
            <span className="doc-type-badge">{document.doc_type}</span>
          </div>

          <div style={{ display: 'flex', gap: '16px', flexWrap: 'wrap' }}>
            <div className="doc-date-badge">
              <Calendar size={12} />
              <span>Doc Date: {document.doc_date}</span>
            </div>
            <div className="doc-date-badge">
              <Layers size={12} />
              <span>Pages: {document.pages.length}</span>
            </div>
            <div className="doc-date-badge">
              <Hash size={12} />
              <span>Claims: {claims.length}</span>
            </div>
          </div>
        </div>

        {document.pages.length > 1 && (
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <span style={{ fontSize: '12px', color: 'var(--text-muted)' }}>Page:</span>
            {document.pages.map((p, idx) => (
              <button
                key={idx}
                className={`btn btn-sm ${currentPageIndex === idx ? 'btn-primary' : 'btn-secondary'}`}
                onClick={() => setCurrentPageIndex(idx)}
              >
                Page {p.page_number}
              </button>
            ))}
          </div>
        )}

        {activeTab === 'text' && (
          <div className="doc-content-viewer">
            {renderHighlightedText(currentPage?.text || '')}
          </div>
        )}

        {activeTab === 'tables' && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '14px' }}>
            {currentPage?.tables && currentPage.tables.length > 0 ? (
              currentPage.tables.map((table, tIdx) => (
                <div key={tIdx} style={{ background: '#080c14', border: '1px solid var(--border-subtle)', borderRadius: 'var(--radius-md)', padding: '12px', overflowX: 'auto' }}>
                  {table.title && (
                    <h4 style={{ fontSize: '12px', fontWeight: 700, marginBottom: '8px', color: '#93c5fa' }}>
                      {table.title}
                    </h4>
                  )}
                  <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '12px', textAlign: 'left' }}>
                    <thead>
                      <tr style={{ borderBottom: '1px solid var(--border-medium)', color: 'var(--text-secondary)' }}>
                        {table.headers.map((h, hIdx) => (
                          <th key={hIdx} style={{ padding: '8px', fontWeight: 600 }}>{h}</th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {table.rows.map((row, rIdx) => (
                        <tr key={rIdx} style={{ borderBottom: '1px solid var(--border-subtle)', fontFamily: 'var(--font-mono)' }}>
                          {row.map((cell, cIdx) => (
                            <td key={cIdx} style={{ padding: '8px' }}>{cell}</td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              ))
            ) : (
              <div style={{ textAlign: 'center', padding: '30px', color: 'var(--text-muted)', fontSize: '13px' }}>
                No structured tables detected on this page.
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};
