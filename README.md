# DocuMind AI — Multimodal Document Intelligence & Web Evidence Verification Platform

DocuMind AI is an enterprise-grade AI/ML document intelligence platform designed to move beyond traditional PDF chatbots by pairing **Multimodal OCR & Layout Understanding** with **Internal Arithmetic & Logical Consistency Checking**, **Atomic Claim Extraction**, and an **Evidence-Based Multi-Source Web Verification Engine**.

---

## 🌟 Key Capabilities & Architectural Highlights

1. **Multimodal Document Understanding & Layout Ingestion**:
   - Parses complex PDF structures, scanned document text, metadata, and tabular data.
   - Preserves line items, headers, footnotes, and publication timestamps.

2. **Internal Document Consistency Engine (Math & Logic)**:
   - Evaluates arithmetic across tabular line items: $\text{Qty} \times \text{Unit Price} = \text{Line Total}$.
   - Detects discrepancies between the calculated sum of line items and the stated subtotal (e.g. Invoice calculated items sum of ₹840,000 vs. declared subtotal of ₹820,000 $\rightarrow$ Flags ₹20,000 understatement defect).
   - Recalculates taxes (GST/VAT) and flags downstream Grand Total errors.
   - Evaluates intra-document logical consistency (e.g. chronological ordering of dates).

3. **Atomic Claim Extraction & In-Document Coordinate Anchoring**:
   - Splits narrative text and table rows into atomic verifiable statements.
   - Categorizes claims into types: `Financial/Revenue`, `Numerical/Workforce`, `Temporal/Founding`, `Entity/Leadership`, `Statistical/Clinical`, `Identifier/Registry`, and `Forward-Looking/Roadmap`.
   - Links each claim directly to its exact page number and text snippet anchor.

4. **Source Reliability Engine (Tier 1 to Tier 4)**:
   - **Tier 1 (Very High, 0.95–1.00)**: Official Government Portals (`.gov`, `sec.gov`, `mca.gov.in`, `fda.gov`), Verified Company Investor Relations / 10-Ks, Peer-Reviewed Scientific Journals (`Nature`, `IEEE`, `PubMed`).
   - **Tier 2 (High, 0.80–0.94)**: Major Financial & Wire Agencies (`Reuters`, `Bloomberg`, `Financial Times`, `WSJ`, `AP News`), Curated Market Databases (`Crunchbase`, `PitchBook`, `Statista`).
   - **Tier 3 (Moderate, 0.50–0.79)**: Community Encyclopedias (`Wikipedia`, `Wikidata`), Reputable Tech Publications (`TechCrunch`, `The Verge`).
   - **Tier 4 (Low / Very Low, 0.10–0.49)**: Unverified social media, forum threads, personal blog posts.

5. **Temporal Grounding (Document-Time Truth vs. Current Truth)**:
   - Evaluates publication year against the current year.
   - Distinguishes claims that were valid when written from modern realities (e.g. Dr. Arthur Vance was CEO in 2023, but Elena Rostova succeeded him in 2025 $\rightarrow$ Flagged as `🟡 OUTDATED`).

6. **Nuanced Verification Verdicts**:
   - 🟢 **SUPPORTED**: High consensus across reputable sources.
   - 🔴 **CONTRADICTED**: Direct conflict with authoritative sources with computed delta (e.g. "Doc claims 50,000 employees vs. SEC 10-K reports 42,100 $\rightarrow$ Discrepancy of ~7,900").
   - 🟡 **OUTDATED**: Historically accurate at publication, superseded by modern facts.
   - 🟠 **CONFLICTING EVIDENCE**: Disagreement across Tier 1/Tier 2 sources.
   - ⚪ **UNABLE TO VERIFY**: Insufficient or low-reliability evidence (never falsely claimed to be incorrect).

7. **Multimodal Conversational RAG Assistant**:
   - Interactive Q&A grounded in document text, extracted tables, internal math audits, and verified web evidence.
   - Answers queries like *"What was the total tax?"*, *"Show calculation errors"*, *"Why is the employee count contradicted?"*, or *"Explain the CEO transition"*.

8. **Audit-Ready Verification Dossier Export**:
   - 1-Click export to structured JSON & printable audit reports containing trust scores, breakdown statistics, and full citation cards.

---

## 🚀 How to Run Locally

### 1. Backend (FastAPI Python)
```bash
cd backend
python -m pip install -r requirements.txt
python run.py
```
*Backend runs on `http://127.0.0.1:8005` (Health check at `/health`, API prefix at `/api`).*

### 2. Frontend (React + TypeScript Vite)
```bash
cd frontend
npm install
npm run dev
```
*Frontend runs on `http://localhost:5173`.*

---

## 📊 Preloaded Benchmark Datasets

1. **Apex Global Technologies — 2023 Corporate 10-K Annual Filing**:
   - Verified founding date (Seattle 1998 $\rightarrow$ Supported).
   - Exaggerated headcount (Claim: 50,000 vs. SEC 10-K: 42,100 $\rightarrow$ Contradicted).
   - Outdated CEO (Claim: Dr. Arthur Vance $\rightarrow$ Outdated, superseded by Elena Rostova in 2025).
   - Audited Revenue ($14.2B $\rightarrow$ Supported).
   - Speculative Quantum Silicon roadmap (2027 $\rightarrow$ Unverified).

2. **GlobalTech Hardware Solutions — Tax Invoice #INV-2026-8841**:
   - Tabular line items sum to ₹840,000.
   - Stated Subtotal is ₹820,000 (🚨 ₹20,000 arithmetic defect detected).
   - GSTIN verified against Government GST Registry.

3. **BioPharma Innovations — Phase III Clinical Trial Summary**:
   - 12,400 participants across 84 centers (Supported by ClinicalTrials.gov).
   - 46.2% MACE risk reduction (Supported by FDA Briefing documents).
