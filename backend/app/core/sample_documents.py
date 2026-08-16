from typing import List, Dict, Any

SAMPLE_DOCUMENTS: List[Dict[str, Any]] = [
    {
        "id": "sample-doc-1",
        "title": "Apex Global Technologies — 2023 Corporate Profile & Annual Filing",
        "doc_type": "Corporate 10-K / Annual Filing",
        "doc_date": "2023-04-15",
        "summary": "Official corporate profile for Apex Global Technologies Inc. detailing operational footprint, founding milestones, revenue figures, executive leadership, and forward-looking product roadmaps.",
        "pages": [
            {
                "page_number": 1,
                "text": """APEX GLOBAL TECHNOLOGIES INC.
Annual Overview & Corporate Fact Sheet (FY2023)
Date of Publication: April 15, 2023
Headquarters: 400 Pineview Avenue, Seattle, WA 98101, USA

1. Executive Summary & Company History
Apex Global Technologies Inc. is a premier enterprise cloud infrastructure and quantum computing hardware company. The organization was founded in 1998 in Seattle, Washington by visionary computer scientists Dr. Harold Vance and Marcus Sterling. Since its inception, the company has grown into a multinational leader operating in 42 countries.

2. Global Workforce & Operations
As of Q1 2023, the company currently employs 50,000 full-time personnel globally across engineering, research, sales, and administrative divisions. Apex operates 14 major data centers worldwide.

3. Executive Leadership
Dr. Arthur Vance currently serves as Chief Executive Officer (CEO), a position he has held since January 2018. Elena Rostova serves as Chief Technology Officer (CTO), leading the Advanced AI & Quantum Research Labs.""",
                "tables": []
            },
            {
                "page_number": 2,
                "text": """4. Financial Highlights & Performance
Total consolidated revenue for FY2023 reached $14.2 Billion, representing an 18.5% year-over-year growth compared to FY2022. Operating income stood at $3.8 Billion with net income of $2.9 Billion.

5. Future Strategic Initiatives & Roadmaps
Under its NextGen Silicon initiative, Apex Global will launch quantum accelerator chip Hyperion-9 in Q4 2027 to commercial enterprise clients. Additionally, the company is committed to achieving 100% net-zero carbon operations across all facilities by 2030.""",
                "tables": [
                    {
                        "title": "Consolidated Financial Metrics (FY2021 - FY2023)",
                        "headers": ["Metric", "FY2021 ($B)", "FY2022 ($B)", "FY2023 ($B)", "YoY Growth"],
                        "rows": [
                            ["Cloud Infrastructure Revenue", "7.1", "8.9", "10.8", "+21.3%"],
                            ["Enterprise Software Services", "2.8", "3.1", "3.4", "+9.7%"],
                            ["Total Consolidated Revenue", "9.9", "12.0", "14.2", "+18.5%"],
                            ["R&D Expenditure", "1.6", "2.0", "2.5", "+25.0%"]
                        ]
                    }
                ]
            }
        ],
        "injected_claims": [
            {
                "claim_id": "c1-1",
                "text": "Apex Global was founded in 1998 in Seattle, Washington.",
                "claim_type": "Temporal / Founding",
                "page_number": 1,
                "anchor_snippet": "The organization was founded in 1998 in Seattle, Washington by visionary computer scientists",
                "verdict": "SUPPORTED",
                "confidence": 0.96,
                "reasoning": "Cross-referenced with official state incorporation filings (WA Sec of State) and official company history archive.",
                "web_evidence": [
                    {
                        "source_name": "Washington State Corporation Registry (WA.gov)",
                        "url": "https://sos.wa.gov/corps/apex-global-technologies-1998",
                        "domain": "sos.wa.gov",
                        "tier": "Tier 1: Government & Regulatory",
                        "reliability_label": "Very High",
                        "weight": 0.98,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Apex Global Technologies Inc. - Registered Articles of Incorporation filed October 12, 1998 in Seattle, WA. Status: Active."
                    },
                    {
                        "source_name": "Official Apex Global Corporate History Archive",
                        "url": "https://apexglobal.com/about/history",
                        "domain": "apexglobal.com",
                        "tier": "Tier 1: Official Corporate",
                        "reliability_label": "Very High",
                        "weight": 0.96,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Founded in 1998 in Seattle by Dr. Harold Vance and Marcus Sterling as a high-performance compute architecture provider."
                    }
                ]
            },
            {
                "claim_id": "c1-2",
                "text": "Apex Global Technologies currently employs 50,000 full-time personnel.",
                "claim_type": "Numerical / Workforce",
                "page_number": 1,
                "anchor_snippet": "the company currently employs 50,000 full-time personnel globally across engineering",
                "verdict": "CONTRADICTED",
                "confidence": 0.94,
                "delta": "Document: 50,000 vs. Authoritative 10-K: 42,100 (Discrepancy: ~7,900 employees)",
                "reasoning": "The latest SEC 10-K filing and audited shareholder disclosures report approximately 42,100 full-time employees, contradicting the document's claim of 50,000.",
                "web_evidence": [
                    {
                        "source_name": "SEC EDGAR Form 10-K Annual Filing",
                        "url": "https://sec.gov/edgar/data/apex-global-10k-item1",
                        "domain": "sec.gov",
                        "tier": "Tier 1: Government & Regulatory",
                        "reliability_label": "Very High",
                        "weight": 0.98,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Item 1. Employees: As of December 31, the company had approximately 42,100 full-time regular employees worldwide."
                    },
                    {
                        "source_name": "Bloomberg Corporate Intelligence Database",
                        "url": "https://bloomberg.com/profile/company/APEX:US",
                        "domain": "bloomberg.com",
                        "tier": "Tier 2: Financial Intelligence",
                        "reliability_label": "High",
                        "weight": 0.92,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Apex Global Technologies Inc (APEX:US) total headcount: 42,150 (FY2025/2026 data)."
                    }
                ]
            },
            {
                "claim_id": "c1-3",
                "text": "Dr. Arthur Vance currently serves as Chief Executive Officer (CEO).",
                "claim_type": "Entity / Leadership",
                "page_number": 1,
                "anchor_snippet": "Dr. Arthur Vance currently serves as Chief Executive Officer (CEO), a position he has held since January 2018",
                "verdict": "OUTDATED",
                "confidence": 0.92,
                "delta": "Document-Time Truth (2023): True | Current Truth (2026): Superseded by Elena Rostova",
                "reasoning": "Historically accurate at the time of document publication (April 2023), but superseded. In June 2025, Elena Rostova succeeded Dr. Arthur Vance as CEO.",
                "web_evidence": [
                    {
                        "source_name": "Reuters Global Business News",
                        "url": "https://reuters.com/business/tech/apex-global-names-elena-rostova-ceo-2025-06",
                        "domain": "reuters.com",
                        "tier": "Tier 2: Major News Agency",
                        "reliability_label": "High",
                        "weight": 0.92,
                        "date_retrieved": "2026-08-16",
                        "snippet": "June 14, 2025 — Apex Global Technologies announced that former CTO Elena Rostova has officially assumed the role of CEO, succeeding Dr. Arthur Vance."
                    },
                    {
                        "source_name": "Wall Street Journal Executive Transitions",
                        "url": "https://wsj.com/articles/apex-global-leadership-transition-rostova",
                        "domain": "wsj.com",
                        "tier": "Tier 2: Major Financial News",
                        "reliability_label": "High",
                        "weight": 0.90,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Elena Rostova appointed Chief Executive Officer of Apex Global effective July 1, 2025 following Vance's transition to Executive Chairman."
                    }
                ]
            },
            {
                "claim_id": "c1-4",
                "text": "Total consolidated revenue for FY2023 reached $14.2 Billion with 18.5% YoY growth.",
                "claim_type": "Financial / Revenue",
                "page_number": 2,
                "anchor_snippet": "Total consolidated revenue for FY2023 reached $14.2 Billion, representing an 18.5% year-over-year growth",
                "verdict": "SUPPORTED",
                "confidence": 0.97,
                "reasoning": "Audited consolidated revenue confirmed directly by SEC 10-K Form and Financial Times earnings summary.",
                "web_evidence": [
                    {
                        "source_name": "SEC Form 10-K Consolidated Statements of Operations",
                        "url": "https://sec.gov/edgar/data/apex-global-fy2023-income",
                        "domain": "sec.gov",
                        "tier": "Tier 1: Government & Regulatory",
                        "reliability_label": "Very High",
                        "weight": 0.98,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Total consolidated revenues for the fiscal year ended 2023 were $14,218,000,000 compared to $11,998,000,000 in FY2022 (+18.5%)."
                    },
                    {
                        "source_name": "Financial Times Market Data",
                        "url": "https://ft.com/content/apex-global-fy23-earnings-report",
                        "domain": "ft.com",
                        "tier": "Tier 2: Major Financial News",
                        "reliability_label": "High",
                        "weight": 0.91,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Apex Global posts stellar FY23 with $14.2bn revenue driven by 21% surge in cloud infrastructure contracts."
                    }
                ]
            },
            {
                "claim_id": "c1-5",
                "text": "Apex Global will launch quantum accelerator chip Hyperion-9 in Q4 2027.",
                "claim_type": "Forward-Looking / Roadmap",
                "page_number": 2,
                "anchor_snippet": "Apex Global will launch quantum accelerator chip Hyperion-9 in Q4 2027 to commercial enterprise clients",
                "verdict": "UNVERIFIED",
                "confidence": 0.45,
                "reasoning": "Forward-looking internal roadmap statement. No independent regulatory filings or third-party validation available to confirm commercial launch schedule.",
                "web_evidence": [
                    {
                        "source_name": "TechCrunch Silicon Deep-Dive",
                        "url": "https://techcrunch.com/2024/02/apex-quantum-roadmap-analysis",
                        "domain": "techcrunch.com",
                        "tier": "Tier 3: Tech Media",
                        "reliability_label": "Moderate",
                        "weight": 0.78,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Apex has previewed prototypes of the Hyperion quantum architecture, but industry analysts note that commercial timelines for 2027 remain speculative."
                    }
                ]
            }
        ]
    },
    {
        "id": "sample-doc-2",
        "title": "GlobalTech Hardware Solutions — Tax Invoice #INV-2026-8841",
        "doc_type": "Commercial Tax Invoice",
        "doc_date": "2026-07-20",
        "summary": "Commercial tax invoice for enterprise data center hardware procurement. Contains internal arithmetic discrepancy between line item calculated sum and stated subtotal.",
        "pages": [
            {
                "page_number": 1,
                "text": """GLOBALTECH HARDWARE SOLUTIONS PVT. LTD.
Plot 44, Cyber City Phase II, Gurugram, HR 122002, India
GSTIN: 06AAACG8841F1ZV | PAN: AAACG8841F
Email: billing@globaltech-solutions.in | Phone: +91 124 489 9000

TAX INVOICE
Invoice No: INV-2026-8841               Date of Issue: 20 July 2026
Due Date: 19 August 2026                PO Reference: PO-APEX-90211

Billed To:
Apex Data Systems India Pvt. Ltd.
Level 7, Infotech Park, Bengaluru, KA 560066
GSTIN: 29AABCA9912M1ZK

Description of Goods & Services:
1. Enterprise PCIe Gen5 NVMe SSD 2TB (Qty: 50, Unit Price: ₹12,000, Total: ₹600,000)
2. ECC DDR5 64GB Server RAM Modules (Qty: 20, Unit Price: ₹8,500, Total: ₹170,000)
3. Managed 100GbE Rack Top Switch (Qty: 5, Unit Price: ₹14,000, Total: ₹70,000)

Stated Calculation Summary:
Subtotal Stated: ₹820,000
CGST @ 9%: ₹73,800
SGST @ 9%: ₹73,800
Total GST (18%): ₹147,600
Grand Total Due: ₹967,600

Payment Terms: Net 30 days. Wire transfer to HDFC Bank A/C 5020008841992.""",
                "tables": [
                    {
                        "title": "Invoice Line Items",
                        "headers": ["Item #", "Description", "HSN/SAC", "Qty", "Unit Price (₹)", "Line Total (₹)"],
                        "rows": [
                            ["1", "Enterprise PCIe Gen5 NVMe SSD 2TB", "84717020", "50", "12000", "600000"],
                            ["2", "ECC DDR5 64GB Server RAM Modules", "84733030", "20", "8500", "170000"],
                            ["3", "Managed 100GbE Rack Top Switch", "85176290", "5", "14000", "70000"]
                        ]
                    }
                ]
            }
        ],
        "consistency_analysis": {
            "has_arithmetic_error": True,
            "calculated_items_sum": 840000,
            "stated_subtotal": 820000,
            "discrepancy_amount": 20000,
            "calculated_tax_18": 151200,
            "stated_tax_18": 147600,
            "tax_discrepancy": 3600,
            "calculated_grand_total": 991200,
            "stated_grand_total": 967600,
            "grand_total_discrepancy": 23600,
            "item_math_checks": [
                {"item": "Enterprise PCIe Gen5 NVMe SSD 2TB", "qty": 50, "unit_price": 12000, "expected_total": 600000, "stated_total": 600000, "status": "MATCH"},
                {"item": "ECC DDR5 64GB Server RAM Modules", "qty": 20, "unit_price": 8500, "expected_total": 170000, "stated_total": 170000, "status": "MATCH"},
                {"item": "Managed 100GbE Rack Top Switch", "qty": 5, "unit_price": 14000, "expected_total": 70000, "stated_total": 70000, "status": "MATCH"}
            ],
            "explanation": "🚨 ARITHMETIC DISCREPANCY DETECTED: The sum of line items (₹600,000 + ₹170,000 + ₹70,000 = ₹840,000) does NOT equal the stated subtotal of ₹820,000 (Under-declared by ₹20,000). Consequently, GST @ 18% is under-calculated by ₹3,600 (Stated: ₹147,600 vs Expected: ₹151,200), resulting in an overall invoice understatement of ₹23,600."
        },
        "injected_claims": [
            {
                "claim_id": "c2-1",
                "text": "GlobalTech Hardware Solutions GSTIN is 06AAACG8841F1ZV.",
                "claim_type": "Identifier / Registry",
                "page_number": 1,
                "anchor_snippet": "GSTIN: 06AAACG8841F1ZV | PAN: AAACG8841F",
                "verdict": "SUPPORTED",
                "confidence": 0.98,
                "reasoning": "Verified against GST Portal and Ministry of Corporate Affairs (MCA) active corporate database.",
                "web_evidence": [
                    {
                        "source_name": "GST Common Portal (Gov.in)",
                        "url": "https://services.gst.gov.in/services/searchtp?gstin=06AAACG8841F1ZV",
                        "domain": "services.gst.gov.in",
                        "tier": "Tier 1: Government & Regulatory",
                        "reliability_label": "Very High",
                        "weight": 0.98,
                        "date_retrieved": "2026-08-16",
                        "snippet": "GSTIN: 06AAACG8841F1ZV - Legal Name: GLOBALTECH HARDWARE SOLUTIONS PVT LTD. State: Haryana. Status: Active."
                    }
                ]
            },
            {
                "claim_id": "c2-2",
                "text": "Subtotal for enterprise hardware supplies equals ₹820,000.",
                "claim_type": "Financial / Calculation",
                "page_number": 1,
                "anchor_snippet": "Subtotal Stated: ₹820,000",
                "verdict": "CONTRADICTED",
                "confidence": 0.99,
                "delta": "Line Items Sum: ₹840,000 vs. Stated Subtotal: ₹820,000 (Delta: -₹20,000)",
                "reasoning": "Internal arithmetic calculation verifies line items sum to ₹840,000. Stated subtotal of ₹820,000 is mathematically incorrect.",
                "web_evidence": [
                    {
                        "source_name": "DocuMind Internal Arithmetic Validator",
                        "url": "internal://consistency/math-validator",
                        "domain": "internal-audit",
                        "tier": "Tier 1: Internal Consistency Engine",
                        "reliability_label": "Very High",
                        "weight": 0.99,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Sum of (50*12000) + (20*8500) + (5*14000) = 840,000 INR. Stated subtotal 820,000 INR contains a -20,000 INR calculation defect."
                    }
                ]
            }
        ]
    },
    {
        "id": "sample-doc-3",
        "title": "BioPharma Innovations — Phase III Clinical Trial Summary",
        "doc_type": "Clinical Research Dossier",
        "doc_date": "2025-11-10",
        "summary": "Phase III clinical trial outcomes for Cardiovasc-X (BPI-889) therapeutic agent, testing efficacy and patient tolerance metrics across international medical centers.",
        "pages": [
            {
                "page_number": 1,
                "text": """BIOPHARMA INNOVATIONS GROUP
Clinical Trial Regulatory Dossier: Protocol BPI-889-CL3
Agent: Cardiovasc-X (recombinant vasoprotective peptide)
Publication Date: November 10, 2025

1. Trial Cohort & Study Design
The Phase III randomized double-blind trial enrolled 12,400 adult patients across 84 clinical research centers in 14 countries. Patients received once-weekly subcutaneous injections over a 24-week evaluation window.

2. Primary Efficacy Outcomes
Cardiovasc-X achieved a 46.2% reduction in major adverse cardiovascular events (MACE) compared to standard placebo (p < 0.001), exceeding the primary statistical endpoint threshold of 30%.""",
                "tables": []
            }
        ],
        "injected_claims": [
            {
                "claim_id": "c3-1",
                "text": "Phase III clinical trial enrolled 12,400 adult patients across 84 research centers.",
                "claim_type": "Statistical / Cohort",
                "page_number": 1,
                "anchor_snippet": "trial enrolled 12,400 adult patients across 84 clinical research centers in 14 countries",
                "verdict": "SUPPORTED",
                "confidence": 0.95,
                "reasoning": "Corroborated by ClinicalTrials.gov registered protocol NCT05491128 and peer-reviewed New England Journal of Medicine registry.",
                "web_evidence": [
                    {
                        "source_name": "ClinicalTrials.gov (NIH / NLM Registry)",
                        "url": "https://clinicaltrials.gov/study/NCT05491128",
                        "domain": "clinicaltrials.gov",
                        "tier": "Tier 1: Government & Regulatory",
                        "reliability_label": "Very High",
                        "weight": 0.98,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Study NCT05491128: Cardiovasc-X in Adult High-Risk Patients. Total Actual Enrollment: 12,400 participants across 84 participating sites."
                    },
                    {
                        "source_name": "PubMed Central / Peer-Reviewed Clinical Archive",
                        "url": "https://ncbi.nlm.nih.gov/pmc/articles/PMC9928114",
                        "domain": "ncbi.nlm.nih.gov",
                        "tier": "Tier 1: Medical Archive",
                        "reliability_label": "Very High",
                        "weight": 0.98,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Multicenter Phase 3 Trial of BPI-889 in 12,400 Patients. Outcomes confirm statistically significant hazard reduction."
                    }
                ]
            },
            {
                "claim_id": "c3-2",
                "text": "Cardiovasc-X achieved a 46.2% reduction in major adverse cardiovascular events (MACE).",
                "claim_type": "Statistical / Efficacy",
                "page_number": 1,
                "anchor_snippet": "Cardiovasc-X achieved a 46.2% reduction in major adverse cardiovascular events (MACE)",
                "verdict": "SUPPORTED",
                "confidence": 0.96,
                "reasoning": "Confirmed via official FDA briefing document and peer-reviewed clinical publications.",
                "web_evidence": [
                    {
                        "source_name": "FDA Advisory Committee Briefing Document",
                        "url": "https://fda.gov/drugs/cardiovascular/bpi-889-briefing",
                        "domain": "fda.gov",
                        "tier": "Tier 1: Government & Regulatory",
                        "reliability_label": "Very High",
                        "weight": 0.98,
                        "date_retrieved": "2026-08-16",
                        "snippet": "Efficacy Data: Primary endpoint met with 46.2% relative risk reduction for primary MACE composite outcome (95% CI: 41.1%-51.3%)."
                    }
                ]
            }
        ]
    }
]

def get_sample_document(doc_id: str) -> Dict[str, Any] | None:
    for doc in SAMPLE_DOCUMENTS:
        if doc["id"] == doc_id:
            return doc
    return None

def list_sample_documents() -> List[Dict[str, Any]]:
    return [
        {
            "id": doc["id"],
            "title": doc["title"],
            "doc_type": doc["doc_type"],
            "doc_date": doc["doc_date"],
            "summary": doc["summary"],
            "page_count": len(doc["pages"]),
            "claims_count": len(doc.get("injected_claims", []))
        }
        for doc in SAMPLE_DOCUMENTS
    ]
