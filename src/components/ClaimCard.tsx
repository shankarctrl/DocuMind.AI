import React from 'react';
import type { Claim } from '../types';
import { CheckCircle, XCircle, Clock, HelpCircle, AlertCircle, ExternalLink, Globe, Shield, RefreshCw } from 'lucide-react';

interface ClaimCardProps {
  claim: Claim;
  isSelected: boolean;
  onSelect: (claim: Claim) => void;
  onInspectEvidence: (claim: Claim) => void;
  onReverify: (claim: Claim) => void;
  isVerifying?: boolean;
}

export const ClaimCard: React.FC<ClaimCardProps> = ({
  claim,
  isSelected,
  onSelect,
  onInspectEvidence,
  onReverify,
  isVerifying,
}) => {
  const getVerdictIcon = (verdict: string) => {
    switch (verdict) {
      case 'SUPPORTED':
        return <CheckCircle size={13} />;
      case 'CONTRADICTED':
        return <XCircle size={13} />;
      case 'OUTDATED':
        return <Clock size={13} />;
      case 'CONFLICTING':
        return <AlertCircle size={13} />;
      default:
        return <HelpCircle size={13} />;
    }
  };

  const getTierColor = (tier?: string) => {
    if (tier?.includes('Tier 1')) return { bg: 'rgba(16, 185, 129, 0.15)', text: '#34d399', border: 'rgba(16, 185, 129, 0.3)' };
    if (tier?.includes('Tier 2')) return { bg: 'rgba(59, 130, 246, 0.15)', text: '#60a5fa', border: 'rgba(59, 130, 246, 0.3)' };
    if (tier?.includes('Tier 3')) return { bg: 'rgba(245, 158, 11, 0.15)', text: '#fbbf24', border: 'rgba(245, 158, 11, 0.3)' };
    return { bg: 'rgba(239, 68, 68, 0.15)', text: '#f87171', border: 'rgba(239, 68, 68, 0.3)' };
  };

  return (
    <div className={`claim-card ${isSelected ? 'selected' : ''}`} onClick={() => onSelect(claim)}>
      <div className="claim-header">
        <span className="claim-type-tag">{claim.claim_type}</span>
        <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
          <span className={`verdict-badge ${claim.verdict}`}>
            {getVerdictIcon(claim.verdict)}
            {claim.verdict}
          </span>
          {claim.confidence > 0 && (
            <span style={{ fontSize: '11px', color: 'var(--text-muted)', fontFamily: 'var(--font-mono)' }}>
              {Math.round(claim.confidence * 100)}%
            </span>
          )}
        </div>
      </div>

      <p className="claim-statement">"{claim.text}"</p>

      <div className="claim-anchor">
        <span>Page {claim.page_number}</span>
        <span>•</span>
        <span style={{ color: 'var(--text-muted)', fontStyle: 'italic' }}>
          Anchor: "{claim.anchor_snippet.substring(0, 60)}..."
        </span>
      </div>

      {claim.verdict === 'CONTRADICTED' && claim.delta && (
        <div className="claim-delta-alert">
          <AlertCircle size={14} style={{ flexShrink: 0 }} />
          <span>{claim.delta}</span>
        </div>
      )}

      {claim.verdict === 'OUTDATED' && (
        <div className="claim-outdated-alert">
          <Clock size={14} style={{ flexShrink: 0 }} />
          <span>{claim.delta || 'Historically accurate at publication date, but superseded in recent records.'}</span>
        </div>
      )}

      {claim.reasoning && (
        <p className="claim-reasoning-text">
          <strong style={{ color: 'var(--text-primary)' }}>Reasoning: </strong>
          {claim.reasoning}
        </p>
      )}

      {claim.web_evidence && claim.web_evidence.length > 0 && (
        <div className="evidence-sources-box">
          <div className="evidence-header">
            <span style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
              <Globe size={11} />
              Web Evidence Sources ({claim.web_evidence.length})
            </span>
            {claim.authority_score && (
              <span style={{ color: 'var(--status-supported)', fontFamily: 'var(--font-mono)' }}>
                Authority: {Math.round(claim.authority_score * 100)}%
              </span>
            )}
          </div>

          {claim.web_evidence.slice(0, 2).map((source, idx) => {
            const style = getTierColor(source.tier);
            return (
              <div key={idx} className="source-item-row">
                <div className="source-title-row">
                  <a
                    href={source.url}
                    target="_blank"
                    rel="noreferrer"
                    className="source-name"
                    onClick={(e) => e.stopPropagation()}
                  >
                    {source.source_name}
                    <ExternalLink size={10} style={{ marginLeft: '4px', verticalAlign: 'middle' }} />
                  </a>
                  <span
                    className="tier-badge"
                    style={{ background: style.bg, color: style.text, border: `1px solid ${style.border}` }}
                  >
                    <Shield size={9} style={{ marginRight: '3px', verticalAlign: 'middle' }} />
                    {source.tier.split(':')[0]}
                  </span>
                </div>
                <p className="source-snippet">"{source.snippet}"</p>
              </div>
            );
          })}
        </div>
      )}

      <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '8px', marginTop: '4px' }}>
        <button
          className="btn btn-secondary btn-sm"
          onClick={(e) => {
            e.stopPropagation();
            onInspectEvidence(claim);
          }}
        >
          Inspect Evidence ({claim.web_evidence?.length || 0})
        </button>

        <button
          className="btn btn-ghost btn-sm"
          onClick={(e) => {
            e.stopPropagation();
            onReverify(claim);
          }}
          disabled={isVerifying}
          title="Re-verify with fresh web search"
        >
          <RefreshCw size={12} className={isVerifying ? 'spin-animation' : ''} />
          Re-verify
        </button>
      </div>
    </div>
  );
};
