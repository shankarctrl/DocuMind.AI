import React from 'react';
import type { VerificationReportData } from '../types';
import { Award } from 'lucide-react';

interface VerificationReportProps {
  report: VerificationReportData | null;
}

export const VerificationReport: React.FC<VerificationReportProps> = ({ report }) => {
  if (!report) return null;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '14px' }}>
      <div className="summary-deck">
        <div className="stat-card">
          <span className="stat-label">Doc Trust Index</span>
          <div className="stat-value-group">
            <span
              className="stat-number"
              style={{
                color: report.trust_score >= 75 ? 'var(--status-supported)' : 'var(--status-contradicted)',
              }}
            >
              {report.trust_score}
            </span>
            <span className="stat-sub">/ 100</span>
          </div>
          <span style={{ fontSize: '11px', color: 'var(--text-muted)' }}>
            {report.trust_score >= 75 ? 'High factual integrity' : 'Critical discrepancies detected'}
          </span>
        </div>

        <div className="stat-card">
          <span className="stat-label">Supported Claims</span>
          <div className="stat-value-group">
            <span className="stat-number" style={{ color: 'var(--status-supported)' }}>
              {report.counts.supported}
            </span>
            <span className="stat-sub">/ {report.total_claims}</span>
          </div>
          <span style={{ fontSize: '11px', color: 'var(--text-muted)' }}>
            {Math.round((report.counts.supported / (report.total_claims || 1)) * 100)}% verified
          </span>
        </div>

        <div className="stat-card">
          <span className="stat-label">Contradictions</span>
          <div className="stat-value-group">
            <span className="stat-number" style={{ color: 'var(--status-contradicted)' }}>
              {report.counts.contradicted}
            </span>
            <span className="stat-sub">issues</span>
          </div>
          <span style={{ fontSize: '11px', color: 'var(--text-muted)' }}>
            Direct web discrepancies
          </span>
        </div>

        <div className="stat-card">
          <span className="stat-label">Temporally Outdated</span>
          <div className="stat-value-group">
            <span className="stat-number" style={{ color: 'var(--status-outdated)' }}>
              {report.counts.outdated}
            </span>
            <span className="stat-sub">claims</span>
          </div>
          <span style={{ fontSize: '11px', color: 'var(--text-muted)' }}>
            Valid then, changed now
          </span>
        </div>
      </div>

      <div style={{ background: 'var(--bg-surface-elevated)', border: '1px solid var(--border-subtle)', borderRadius: 'var(--radius-md)', padding: '14px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
          <span style={{ fontSize: '12px', fontWeight: 700, color: 'var(--text-primary)', display: 'flex', alignItems: 'center', gap: '6px' }}>
            <Award size={14} color="var(--color-primary)" />
            Source Authority & Reliability Spectrum ({report.sources_analyzed_count} Sources)
          </span>
          <span style={{ fontSize: '12px', color: 'var(--status-supported)', fontWeight: 700, fontFamily: 'var(--font-mono)' }}>
            Avg Score: {Math.round(report.average_source_authority * 100)}%
          </span>
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '8px', fontSize: '11px' }}>
          <div style={{ background: 'rgba(16, 185, 129, 0.1)', padding: '8px', borderRadius: 'var(--radius-sm)', border: '1px solid rgba(16, 185, 129, 0.2)' }}>
            <span style={{ color: '#34d399', fontWeight: 700 }}>Tier 1: Gov & Regulatory</span>
            <div style={{ fontSize: '13px', fontWeight: 800, marginTop: '2px', color: '#fff' }}>
              {report.source_tier_distribution?.['Tier 1'] || 0} Sources
            </div>
          </div>

          <div style={{ background: 'rgba(59, 130, 246, 0.1)', padding: '8px', borderRadius: 'var(--radius-sm)', border: '1px solid rgba(59, 130, 246, 0.2)' }}>
            <span style={{ color: '#60a5fa', fontWeight: 700 }}>Tier 2: Major News</span>
            <div style={{ fontSize: '13px', fontWeight: 800, marginTop: '2px', color: '#fff' }}>
              {report.source_tier_distribution?.['Tier 2'] || 0} Sources
            </div>
          </div>

          <div style={{ background: 'rgba(245, 158, 11, 0.1)', padding: '8px', borderRadius: 'var(--radius-sm)', border: '1px solid rgba(245, 158, 11, 0.2)' }}>
            <span style={{ color: '#fbbf24', fontWeight: 700 }}>Tier 3: Encyclopedia</span>
            <div style={{ fontSize: '13px', fontWeight: 800, marginTop: '2px', color: '#fff' }}>
              {report.source_tier_distribution?.['Tier 3'] || 0} Sources
            </div>
          </div>

          <div style={{ background: 'rgba(239, 68, 68, 0.1)', padding: '8px', borderRadius: 'var(--radius-sm)', border: '1px solid rgba(239, 68, 68, 0.2)' }}>
            <span style={{ color: '#f87171', fontWeight: 700 }}>Tier 4: Unverified/Blogs</span>
            <div style={{ fontSize: '13px', fontWeight: 800, marginTop: '2px', color: '#fff' }}>
              {report.source_tier_distribution?.['Tier 4'] || 0} Sources
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
