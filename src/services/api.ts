import type { DocumentData, SampleDocSummary, ConsistencyAnalysis, Claim, VerificationReportData } from '../types';

const API_BASE = 'http://127.0.0.1:8005/api';

export async function fetchSampleDocs(): Promise<SampleDocSummary[]> {
  const res = await fetch(`${API_BASE}/documents/samples`);
  if (!res.ok) throw new Error('Failed to fetch sample documents');
  return res.json();
}

export async function loadSampleDoc(sampleId: string): Promise<DocumentData> {
  const res = await fetch(`${API_BASE}/documents/sample/${sampleId}`);
  if (!res.ok) throw new Error(`Failed to load sample document: ${sampleId}`);
  return res.json();
}

export async function uploadDoc(file: File): Promise<DocumentData> {
  const formData = new FormData();
  formData.append('file', file);
  const res = await fetch(`${API_BASE}/documents/upload`, {
    method: 'POST',
    body: formData,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Upload failed' }));
    throw new Error(err.detail || 'Upload failed');
  }
  return res.json();
}

export async function analyzeConsistency(docId: string): Promise<ConsistencyAnalysis> {
  const res = await fetch(`${API_BASE}/consistency/analyze`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ doc_id: docId }),
  });
  if (!res.ok) throw new Error('Failed to analyze consistency');
  return res.json();
}

export async function extractClaims(docId: string): Promise<{ doc_id: string; claims_count: number; claims: Claim[] }> {
  const res = await fetch(`${API_BASE}/claims/extract`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ doc_id: docId }),
  });
  if (!res.ok) throw new Error('Failed to extract claims');
  return res.json();
}

export async function verifyAllClaims(docId: string, claims?: Claim[]): Promise<{ doc_id: string; verified_claims: Claim[]; report: VerificationReportData }> {
  const res = await fetch(`${API_BASE}/verification/verify-all`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ doc_id: docId, claims }),
  });
  if (!res.ok) throw new Error('Failed to run multi-source verification');
  return res.json();
}

export async function verifySingleClaim(docId: string, claim: Claim): Promise<Claim> {
  const res = await fetch(`${API_BASE}/verification/verify-claim`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ doc_id: docId, claim }),
  });
  if (!res.ok) throw new Error('Failed to verify claim');
  return res.json();
}

export async function queryDocumentRAG(docId: string, query: string, verifiedClaims?: Claim[]): Promise<{ answer: string; citations: any[] }> {
  const res = await fetch(`${API_BASE}/rag/query`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ doc_id: docId, query, verified_claims: verifiedClaims }),
  });
  if (!res.ok) throw new Error('Failed to process RAG query');
  return res.json();
}
