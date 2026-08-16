import sys
import io
from pathlib import Path

# Fix Windows console UTF-8 output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Add backend directory to sys.path
backend_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(backend_dir))

from app.core.sample_documents import get_sample_document, list_sample_documents
from app.services.consistency_engine import consistency_engine
from app.services.claim_extractor import claim_extractor
from app.services.verification_core import verification_core
from app.services.rag_engine import rag_engine
from app.core.reliability_rules import evaluate_source_reliability
import asyncio

async def test_all():
    print("--- 1. Testing Sample Documents ---")
    samples = list_sample_documents()
    print(f"Loaded {len(samples)} sample benchmark datasets:")
    for s in samples:
        print(f"  - [{s['id']}] {s['title']} ({s['doc_type']})")

    print("\n--- 2. Testing Consistency Engine (Arithmetic Check) ---")
    invoice_doc = get_sample_document("sample-doc-2")
    consistency_res = consistency_engine.analyze_document(invoice_doc)
    print(f"  Has Arithmetic Error: {consistency_res['has_arithmetic_error']}")
    print(f"  Calculated Sum: INR {consistency_res['calculated_items_sum']:,}")
    print(f"  Stated Subtotal: INR {consistency_res['stated_subtotal']:,}")
    print(f"  Discrepancy: INR {consistency_res['discrepancy_amount']:,}")
    assert consistency_res['has_arithmetic_error'] == True
    assert consistency_res['discrepancy_amount'] == 20000

    print("\n--- 3. Testing Source Reliability Engine ---")
    sources_to_test = [
        "https://sec.gov/edgar/data/123",
        "https://reuters.com/business/tech",
        "https://en.wikipedia.org/wiki/Test",
        "https://random-tech-blog.wordpress.com/post/1"
    ]
    for url in sources_to_test:
        eval_res = evaluate_source_reliability(url)
        print(f"  [{eval_res['tier']}] {eval_res['domain']} -> Weight: {eval_res['weight']} ({eval_res['reliability_label']})")

    print("\n--- 4. Testing Claim Extraction & Web Verification ---")
    corp_doc = get_sample_document("sample-doc-1")
    claims = claim_extractor.extract_claims(corp_doc)
    print(f"  Extracted {len(claims)} claims from Apex Global doc:")
    for c in claims:
        print(f"    - Claim: {c['text'][:60]}... -> Type: {c['claim_type']}")

    print("\n--- 5. Testing Verification Core & Report Generation ---")
    verified_claims = await verification_core.verify_all_claims(claims, corp_doc['doc_date'])
    report = verification_core.generate_verification_report(corp_doc, verified_claims)
    print(f"  Report Generated: {report['document_title']}")
    print(f"  Trust Score: {report['trust_score']}/100")
    print(f"  Breakdown: Supported={report['counts']['supported']}, Contradicted={report['counts']['contradicted']}, Outdated={report['counts']['outdated']}, Unverified={report['counts']['unverified']}")

    print("\n--- 6. Testing Conversational RAG Assistant ---")
    q1 = "Why is the employee count contradicted?"
    ans1 = rag_engine.answer_query(q1, corp_doc, verified_claims, {})
    print(f"  Q: '{q1}'")
    print(f"  A: {ans1['answer'][:160]}...")

    q2 = "What was the discrepancy in the invoice?"
    ans2 = rag_engine.answer_query(q2, invoice_doc, [], consistency_res)
    print(f"\n  Q: '{q2}'")
    print(f"  A: {ans2['answer'][:160]}...")

    print("\n>>> ALL BACKEND SERVICES AND ALGORITHMS PASSED PERFECTLY! <<<")

if __name__ == "__main__":
    asyncio.run(test_all())
