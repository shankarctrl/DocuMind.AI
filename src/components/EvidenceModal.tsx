import React from 'react';
import type { Claim } from '../types';
import { X, Globe, Shield, ExternalLink, FileText, CheckCircle, XCircle, Clock, HelpCircle, Layers } from 'lucide-react';

interface EvidenceModalProps {
  claim: Claim | null;
  onClose: () => void;
}

export const EvidenceModal: React.FC<EvidenceModalProps> = ({ claim, onClose }) => {
  if (!claim) return null;

  const getVerdictIcon = (verdict: string) => {
    switch (verdict) {
      case 'SUPPORTED':
        return <CheckCircle size={14} />;
      case 'CONTRADICTED':
        return <XCircle size={14} />;
      case 'OUTDATED':
        return <Clock size={14} />;
      default:
        return <HelpCircle size={14} />;
    }
  };

  const getTierColor = (tier?: string) => {
    if (tier?.includes('Tier 1')) return { bg: 'rgba(16, 185, 129, 0.15)', text: '#34d399', border: 'rgba(16, 185, 129, 0.3)' };
    if (tier?.includes('Tier 2')) return { bg: 'rgba(59, 130, 246, 0.15)', text: '#60a5fa', border: 'rgba(59, 130, 246, 0.3)' };
    if (tier?.includes('Tier 3')) return { bg: 'rgba(245, 158, 11, 0.15)', text: '#fbbf24', border: 'rgba(245, 158, 11, 0.3)' };
    return { bg: 'rgba(239, 68, 68, 0.15)', text: '#f87171', border: 'rgba(239, 68, 68, 0.3)' };
  };

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <Layers size={18} color="var(--color-primary)" />
            <h3 className="modal-title">Evidence & Verification Dossier</h3>
          </div>
          <button className="btn btn-ghost btn-sm" onClick={onClose}>
            <X size={16} />
          </button>
        </div>

        <div className="modal-body">
          <div style={{ background: 'var(--bg-surface-elevated)', padding: '16px', borderRadius: 'var(--radius-lg)', border: '1px solid var(--border-subtle)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px' }}>
              <span className="claim-type-tag">{claim.claim_type}</span>
              <span className={`verdict-badge ${claim.verdict}`}>
                {getVerdictIcon(claim.verdict)}
                {claim.verdict}
              </span>
            </div>
            <p style={{ fontSize: '15px', fontWeight: 700, color: 'var(--text-primary)', marginBottom: '8px' }}>
              "{claim.text}"
            </p>
            <div style={{ display: 'flex', gap: '12px', fontSize: '12px', color: 'var(--text-muted)' }}>
              <span>Page: {claim.page_number}</span>
              <span>Confidence: {Math.round(claim.confidence * 100)}%</span>
            </div>
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '14px' }}>
            <div style={{ background: '#080c14', padding: '14px', borderRadius: 'var(--radius-md)', border: '1px solid var(--border-subtle)' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '6px', marginBottom: '8px', color: '#93c5fa', fontSize: '12px', fontWeight: 700 }}>
                <FileText size={14} />
                <span>Document Anchor Evidence</span>
              </div>
              <p style={{ fontSize: '12px', color: '#cbd5e1', lineHeight: 1.5, fontStyle: 'italic' }}>
                "{claim.anchor_snippet}"
              </p>
              <div style={{ marginTop: '10px', fontSize: '11px', color: 'var(--text-muted)' }}>
                Location: Page {claim.page_number}
              </div>
            </div>

            <div style={{ background: '#080c14', padding: '14px', borderRadius: 'var(--radius-md)', border: '1px solid var(--border-subtle)' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '6px', marginBottom: '8px', color: '#a78bfa', fontSize: '12px', fontWeight: 700 }}>
                <Shield size={14} />
                <span>Verification Reasoning</span>
              </div>
              <p style={{ fontSize: '12px', color: '#cbd5e1', lineHeight: 1.5 }}>
                {claim.reasoning || 'Cross-referenced against multi-source evidence.'}
              </p>
              {claim.delta && (
                <div style={{ marginTop: '8px', fontSize: '11px', color: 'var(--status-contradicted)', fontWeight: 600 }}>
                  Delta: {claim.delta}
                </div>
              )}
            </div>
          </div>

          <div>
            <h4 style={{ fontSize: '13px', fontWeight: 700, marginBottom: '10px', color: 'var(--text-secondary)', display: 'flex', alignItems: 'center', gap: '6px' }}>
              <Globe size={14} />
              Retrieved Web Sources ({claim.web_evidence?.length || 0})
            </h4>

            <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
              {claim.web_evidence?.map((source, idx) => {
                const style = getTierColor(source.tier);
                return (
                  <div
                    key={idx}
                    style={{
                      background: 'var(--bg-surface-elevated)',
                      border: '1px solid var(--border-subtle)',
                      borderRadius: 'var(--radius-md)',
                      padding: '12px 14px',
                      display: 'flex',
                      flexDirection: 'column',
                      gap: '6px',
                    }}
                  >
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <a
                        href={source.url}
                        target="_blank"
                        rel="noreferrer"
                        style={{ fontSize: '13px', fontWeight: 600, color: '#93c5fd', textDecoration: 'none', display: 'flex', alignItems: 'center', gap: '4px' }}
                      >
                        {source.source_name}
                        <ExternalLink size={12} />
                      </a>

                      <span
                        className="tier-badge"
                        style={{ background: style.bg, color: style.text, border: `1px solid ${style.border}` }}
                      >
                        <Shield size={10} style={{ marginRight: '4px', verticalAlign: 'middle' }} />
                        {source.tier}
                      </span>
                    </div>

                    <p style={{ fontSize: '12px', color: 'var(--text-secondary)', fontStyle: 'italic', lineHeight: 1.4 }}>
                      "{source.snippet}"
                    </p>

                    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '11px', color: 'var(--text-muted)', borderTop: '1px solid var(--border-subtle)', paddingTop: '6px', marginTop: '2px' }}>
                      <span>Domain: {source.domain}</span>
                      <span>Retrieved: {source.date_retrieved}</span>
                      <span>Weight: {Math.round(source.weight * 100)}%</span>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
