export interface WebEvidence {
  source_name: string;
  url: string;
  domain: string;
  tier: string;
  tier_level?: number;
  reliability_label: string;
  weight: number;
  badge?: string;
  color?: string;
  date_retrieved: string;
  snippet: string;
  is_authoritative?: boolean;
}

export interface Claim {
  claim_id: string;
  text: string;
  claim_type: string;
  page_number: number;
  anchor_snippet: string;
  verdict: 'SUPPORTED' | 'CONTRADICTED' | 'OUTDATED' | 'CONFLICTING' | 'UNVERIFIED' | 'PENDING';
  confidence: number;
  delta?: string;
  reasoning?: string;
  web_evidence: WebEvidence[];
  authority_score?: number;
  primary_tier?: string;
  tier_counts?: Record<string, number>;
}

export interface TableData {
  title?: string;
  headers: string[];
  rows: string[][];
}

export interface DocumentPage {
  page_number: number;
  text: string;
  tables: TableData[];
}

export interface DocumentData {
  id: string;
  title: string;
  doc_type: string;
  doc_date: string;
  summary?: string;
  pages: DocumentPage[];
  full_text?: string;
  injected_claims?: Claim[];
  consistency_analysis?: ConsistencyAnalysis;
}

export interface ItemMathCheck {
  item: string;
  qty: number;
  unit_price: number;
  expected_total: number;
  stated_total: number;
  status: 'MATCH' | 'MISMATCH';
}

export interface ConsistencyAnalysis {
  has_arithmetic_error: boolean;
  calculated_items_sum: number;
  stated_subtotal: number;
  discrepancy_amount: number;
  calculated_tax_18: number;
  stated_tax_18: number;
  calculated_grand_total: number;
  stated_grand_total: number;
  item_math_checks: ItemMathCheck[];
  has_logic_error?: boolean;
  explanation: string;
}

export interface VerificationReportData {
  document_title: string;
  document_type: string;
  publication_date: string;
  verification_timestamp: string;
  trust_score: number;
  total_claims: number;
  counts: {
    supported: number;
    contradicted: number;
    outdated: number;
    conflicting: number;
    unverified: number;
  };
  high_confidence_claims: number;
  potential_issues: number;
  sources_analyzed_count: number;
  source_tier_distribution: Record<string, number>;
  average_source_authority: number;
  claims: Claim[];
}

export interface SampleDocSummary {
  id: string;
  title: string;
  doc_type: string;
  doc_date: string;
  summary: string;
  page_count: number;
  claims_count: number;
}

export interface ChatCitation {
  source?: string;
  domain?: string;
  tier?: string;
  page?: number;
  snippet?: string;
}

export interface ChatMessage {
  id: string;
  sender: 'user' | 'assistant';
  text: string;
  citations?: ChatCitation[];
  timestamp: string;
}
