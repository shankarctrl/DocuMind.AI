import React from 'react';
import type { ConsistencyAnalysis } from '../types';
import { AlertTriangle, CheckCircle2, Calculator, ArrowRight } from 'lucide-react';

interface ConsistencyPanelProps {
  consistency: ConsistencyAnalysis | null;
}

export const ConsistencyPanel: React.FC<ConsistencyPanelProps> = ({ consistency }) => {
  if (!consistency) return null;

  return (
    <div className={`consistency-alert-box ${consistency.has_arithmetic_error ? 'has-error' : ''}`}>
      <div className="consistency-alert-header">
        <div className="consistency-alert-title">
          {consistency.has_arithmetic_error ? (
            <>
              <AlertTriangle size={16} color="var(--status-contradicted)" />
              <span>Potential Calculation Discrepancy Detected</span>
            </>
          ) : (
            <>
              <CheckCircle2 size={16} color="var(--status-supported)" />
              <span style={{ color: 'var(--status-supported)' }}>Internal Math & Logic Verified</span>
            </>
          )}
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: '4px', fontSize: '11px', color: 'var(--text-muted)' }}>
          <Calculator size={12} />
          <span>Arithmetic Engine</span>
        </div>
      </div>

      {consistency.has_arithmetic_error && (
        <div className="consistency-diff-grid">
          <div className="diff-metric-card">
            <span className="diff-label">Calculated Items Sum</span>
            <span className="diff-value correct">
              ₹{consistency.calculated_items_sum.toLocaleString()}
            </span>
          </div>

          <div className="diff-metric-card">
            <span className="diff-label">Stated Subtotal</span>
            <span className="diff-value error">
              ₹{consistency.stated_subtotal.toLocaleString()}
            </span>
          </div>

          <div className="diff-metric-card">
            <span className="diff-label">Net Discrepancy</span>
            <span className="diff-value error" style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
              <ArrowRight size={12} />
              -₹{consistency.discrepancy_amount.toLocaleString()}
            </span>
          </div>

          <div className="diff-metric-card">
            <span className="diff-label">Calculated Grand Total</span>
            <span className="diff-value correct">
              ₹{consistency.calculated_grand_total.toLocaleString()}
            </span>
          </div>
        </div>
      )}

      {consistency.item_math_checks && consistency.item_math_checks.length > 0 && (
        <div style={{ padding: '10px 16px', background: 'rgba(0,0,0,0.15)', borderTop: '1px solid var(--border-subtle)' }}>
          <span style={{ fontSize: '11px', fontWeight: 600, color: 'var(--text-muted)', textTransform: 'uppercase' }}>
            Line Item Math Audit
          </span>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '6px', marginTop: '6px' }}>
            {consistency.item_math_checks.map((item, idx) => (
              <div key={idx} style={{ display: 'flex', justifyContent: 'space-between', fontSize: '11px', fontFamily: 'var(--font-mono)', color: 'var(--text-secondary)' }}>
                <span>
                  {item.qty} × ₹{item.unit_price.toLocaleString()} ({item.item})
                </span>
                <span style={{ fontWeight: 600, color: item.status === 'MATCH' ? 'var(--status-supported)' : 'var(--status-contradicted)' }}>
                  = ₹{item.expected_total.toLocaleString()} [{item.status}]
                </span>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="diff-explanation-text">
        {consistency.explanation}
      </div>
    </div>
  );
};
