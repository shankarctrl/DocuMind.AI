import { useState, useEffect } from 'react';
import type {
  DocumentData,
  SampleDocSummary,
  Claim,
  ConsistencyAnalysis,
  VerificationReportData,
  ChatMessage,
} from './types';
import {
  fetchSampleDocs,
  loadSampleDoc,
  uploadDoc,
  analyzeConsistency,
  extractClaims,
  verifyAllClaims,
  verifySingleClaim,
  queryDocumentRAG,
} from './services/api';
import { Header } from './components/Header';
import { DocumentViewer } from './components/DocumentViewer';
import { ConsistencyPanel } from './components/ConsistencyPanel';
import { ClaimCard } from './components/ClaimCard';
import { VerificationReport } from './components/VerificationReport';
import { ChatAssistant } from './components/ChatAssistant';
import { EvidenceModal } from './components/EvidenceModal';
import { UploadModal } from './components/UploadModal';
import { Shield, Sparkles, Filter, RefreshCw } from 'lucide-react';

export function App() {
  const [samples, setSamples] = useState<SampleDocSummary[]>([]);
  const [selectedSampleId, setSelectedSampleId] = useState<string>('sample-doc-1');
  const [document, setDocument] = useState<DocumentData | null>(null);
  const [claims, setClaims] = useState<Claim[]>([]);
  const [consistency, setConsistency] = useState<ConsistencyAnalysis | null>(null);
  const [report, setReport] = useState<VerificationReportData | null>(null);
  const [selectedClaim, setSelectedClaim] = useState<Claim | null>(null);
  const [inspectingClaim, setInspectingClaim] = useState<Claim | null>(null);
  const [filterVerdict, setFilterVerdict] = useState<string>('ALL');

  const [isUploading, setIsUploading] = useState<boolean>(false);
  const [isUploadModalOpen, setIsUploadModalOpen] = useState<boolean>(false);
  const [isVerifyingAll, setIsVerifyingAll] = useState<boolean>(false);
  const [verifyingClaimId, setVerifyingClaimId] = useState<string | null>(null);

  // Chat State
  const [chatMessages, setChatMessages] = useState<ChatMessage[]>([
    {
      id: 'init-1',
      sender: 'assistant',
      text: 'Hello! I am DocuMind AI. I have analyzed this document, verified all factual statements against authoritative web records, and cross-checked internal mathematical consistency. How can I assist you?',
      timestamp: 'Just now',
    },
  ]);
  const [isChatLoading, setIsChatLoading] = useState<boolean>(false);

  // Initial load
  useEffect(() => {
    loadInitialSamples();
  }, []);

  const loadInitialSamples = async () => {
    try {
      const sampleList = await fetchSampleDocs();
      setSamples(sampleList);
      if (sampleList.length > 0) {
        handleSelectSample(sampleList[0].id);
      }
    } catch (err) {
      console.error('Failed to fetch samples:', err);
    }
  };

  const handleSelectSample = async (sampleId: string) => {
    setSelectedSampleId(sampleId);
    try {
      const doc = await loadSampleDoc(sampleId);
      setDocument(doc);
      setSelectedClaim(null);

      // Run consistency
      const cons = await analyzeConsistency(sampleId);
      setConsistency(cons);

      // Extract and verify claims
      const claimsRes = await extractClaims(sampleId);
      setClaims(claimsRes.claims);

      // Run verification
      const verifyRes = await verifyAllClaims(sampleId, claimsRes.claims);
      setClaims(verifyRes.verified_claims);
      setReport(verifyRes.report);

      // Reset initial chat welcome
      setChatMessages([
        {
          id: `welcome-${Date.now()}`,
          sender: 'assistant',
          text: `Loaded **${doc.title}** (${doc.doc_type}). Document intelligence extracted ${claimsRes.claims.length} verifiable claims and analyzed mathematical consistency.`,
          timestamp: 'Just now',
        },
      ]);
    } catch (err) {
      console.error('Error loading sample:', err);
    }
  };

  const handleUploadFile = async (file: File) => {
    setIsUploading(true);
    try {
      const doc = await uploadDoc(file);
      setDocument(doc);
      setSelectedSampleId('');
      setSelectedClaim(null);

      const cons = await analyzeConsistency(doc.id);
      setConsistency(cons);

      const claimsRes = await extractClaims(doc.id);
      setClaims(claimsRes.claims);

      const verifyRes = await verifyAllClaims(doc.id, claimsRes.claims);
      setClaims(verifyRes.verified_claims);
      setReport(verifyRes.report);

      setChatMessages([
        {
          id: `upload-${Date.now()}`,
          sender: 'assistant',
          text: `Successfully ingested and parsed **${file.name}**. Identified ${claimsRes.claims.length} factual claims and ran multi-source web verification.`,
          timestamp: 'Just now',
        },
      ]);
    } catch (err: any) {
      alert(`Upload failed: ${err.message}`);
    } finally {
      setIsUploading(false);
    }
  };

  const handleReverifyClaim = async (claim: Claim) => {
    if (!document) return;
    setVerifyingClaimId(claim.claim_id);
    try {
      const updated = await verifySingleClaim(document.id, claim);
      setClaims((prev) => prev.map((c) => (c.claim_id === updated.claim_id ? updated : c)));
      if (selectedClaim?.claim_id === updated.claim_id) {
        setSelectedClaim(updated);
      }
    } catch (err) {
      console.error('Re-verification failed:', err);
    } finally {
      setVerifyingClaimId(null);
    }
  };

  const handleVerifyAll = async () => {
    if (!document) return;
    setIsVerifyingAll(true);
    try {
      const verifyRes = await verifyAllClaims(document.id, claims);
      setClaims(verifyRes.verified_claims);
      setReport(verifyRes.report);
    } catch (err) {
      console.error('Verify all failed:', err);
    } finally {
      setIsVerifyingAll(false);
    }
  };

  const handleSendMessage = async (queryText: string) => {
    if (!document) return;
    const userMsg: ChatMessage = {
      id: `u-${Date.now()}`,
      sender: 'user',
      text: queryText,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    };
    setChatMessages((prev) => [...prev, userMsg]);
    setIsChatLoading(true);

    try {
      const res = await queryDocumentRAG(document.id, queryText, claims);
      const botMsg: ChatMessage = {
        id: `b-${Date.now()}`,
        sender: 'assistant',
        text: res.answer,
        citations: res.citations,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      };
      setChatMessages((prev) => [...prev, botMsg]);
    } catch (err) {
      const errorMsg: ChatMessage = {
        id: `err-${Date.now()}`,
        sender: 'assistant',
        text: 'Sorry, I encountered an error while cross-referencing records.',
        timestamp: 'Just now',
      };
      setChatMessages((prev) => [...prev, errorMsg]);
    } finally {
      setIsChatLoading(false);
    }
  };

  const handleExportReport = () => {
    if (!report) return;
    const dataStr = 'data:text/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(report, null, 2));
    const downloadAnchor = window.document.createElement('a');
    downloadAnchor.setAttribute('href', dataStr);
    downloadAnchor.setAttribute('download', `DocuMind_Verification_Report_${Date.now()}.json`);
    window.document.body.appendChild(downloadAnchor);
    downloadAnchor.click();
    downloadAnchor.remove();
  };

  // Filtered claims
  const filteredClaims = claims.filter((c) => {
    if (filterVerdict === 'ALL') return true;
    return c.verdict === filterVerdict;
  });

  return (
    <div className="app-container">
      {/* Header */}
      <Header
        samples={samples}
        selectedSampleId={selectedSampleId}
        onSelectSample={handleSelectSample}
        onOpenUpload={() => setIsUploadModalOpen(true)}
        onExportReport={handleExportReport}
        trustScore={report?.trust_score}
      />

      {/* Main 3-Column Split Workspace */}
      <main className="main-workspace">
        {/* Column 1: Document & Layout Inspector */}
        <DocumentViewer
          document={document}
          selectedClaim={selectedClaim}
          onSelectClaim={(claim) => setSelectedClaim(claim)}
          claims={claims}
        />

        {/* Column 2: Claims Matrix, Consistency & Evidence Engine */}
        <div className="panel">
          <div className="panel-header">
            <div className="panel-title-group">
              <Shield size={16} color="var(--color-primary)" />
              <span className="panel-title">Verification & Evidence Engine</span>
              <span className="panel-badge">{filteredClaims.length} Claims</span>
            </div>

            <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '4px', background: 'var(--bg-surface-elevated)', padding: '3px 8px', borderRadius: 'var(--radius-md)', border: '1px solid var(--border-subtle)', fontSize: '12px' }}>
                <Filter size={11} color="var(--text-muted)" />
                <select
                  style={{ background: 'transparent', border: 'none', color: 'var(--text-primary)', fontSize: '11px', outline: 'none', cursor: 'pointer' }}
                  value={filterVerdict}
                  onChange={(e) => setFilterVerdict(e.target.value)}
                >
                  <option value="ALL">All Verdicts ({claims.length})</option>
                  <option value="SUPPORTED">Supported</option>
                  <option value="CONTRADICTED">Contradicted</option>
                  <option value="OUTDATED">Outdated</option>
                  <option value="UNVERIFIED">Unverified</option>
                </select>
              </div>

              <button
                className="btn btn-secondary btn-sm"
                onClick={handleVerifyAll}
                disabled={isVerifyingAll}
              >
                <RefreshCw size={12} className={isVerifyingAll ? 'spin-animation' : ''} />
                Verify All
              </button>
            </div>
          </div>

          <div className="panel-body">
            {/* Consistency & Math Engine Check */}
            <ConsistencyPanel consistency={consistency} />

            {/* Executive Verification Summary Deck */}
            <VerificationReport report={report} />

            {/* Claims Matrix List */}
            <div style={{ display: 'flex', flexDirection: 'column', gap: '12px', marginTop: '4px' }}>
              <h3 style={{ fontSize: '13px', fontWeight: 700, color: 'var(--text-primary)', display: 'flex', alignItems: 'center', gap: '6px' }}>
                <Sparkles size={14} color="var(--color-primary)" />
                Extracted Claims & Web Evidence Cards
              </h3>

              {filteredClaims.map((claim) => (
                <ClaimCard
                  key={claim.claim_id}
                  claim={claim}
                  isSelected={selectedClaim?.claim_id === claim.claim_id}
                  onSelect={(c) => setSelectedClaim(c)}
                  onInspectEvidence={(c) => setInspectingClaim(c)}
                  onReverify={handleReverifyClaim}
                  isVerifying={verifyingClaimId === claim.claim_id}
                />
              ))}

              {filteredClaims.length === 0 && (
                <div style={{ textAlign: 'center', padding: '40px 20px', color: 'var(--text-muted)' }}>
                  No claims found matching filter "{filterVerdict}".
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Column 3: Conversational Multimodal RAG Assistant */}
        <ChatAssistant
          messages={chatMessages}
          onSendMessage={handleSendMessage}
          isLoading={isChatLoading}
        />
      </main>

      {/* Deep-Dive Evidence Inspection Modal */}
      <EvidenceModal
        claim={inspectingClaim}
        onClose={() => setInspectingClaim(null)}
      />

      {/* Upload Document Modal */}
      <UploadModal
        isOpen={isUploadModalOpen}
        onClose={() => setIsUploadModalOpen(false)}
        onUpload={handleUploadFile}
        isLoading={isUploading}
      />
    </div>
  );
}

export default App;
