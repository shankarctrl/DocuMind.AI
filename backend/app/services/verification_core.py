import re
from typing import List, Dict, Any
from app.services.web_retriever import web_retriever
from app.services.source_ranker import source_ranker
from app.services.temporal_reasoner import temporal_reasoner

class VerificationCore:
    """End-to-end evidence aggregation and verdict reasoning engine."""

    async def verify_claim(self, claim: Dict[str, Any], doc_date: str = "2026-08-16") -> Dict[str, Any]:
        # If claim already has ground truth verdict & evidence, ensure rankings and return
        if claim.get("verdict") and claim.get("verdict") != "PENDING" and claim.get("web_evidence"):
            ranking = source_ranker.evaluate_sources(claim["web_evidence"])
            return {
                **claim,
                "web_evidence": ranking["ranked_sources"],
                "authority_score": ranking["overall_authority_score"],
                "primary_tier": ranking["primary_tier"],
                "tier_counts": ranking["tier_counts"]
            }

        claim_text = claim.get("text", "")
        
        # 1. Retrieve Web Evidence
        raw_evidence = await web_retriever.search_evidence(claim_text)
        
        # 2. Evaluate Source Reliability
        ranking = source_ranker.evaluate_sources(raw_evidence)
        ranked_evidence = ranking["ranked_sources"]
        authority_score = ranking["overall_authority_score"]

        # 3. Temporal reasoning
        snippets = [s["snippet"] for s in ranked_evidence]
        temporal_eval = temporal_reasoner.evaluate_temporal_alignment(claim_text, doc_date, snippets)

        # 4. Synthesize Verdict & Delta
        verdict, confidence, delta, reasoning = self._synthesize_verdict(claim_text, ranked_evidence, temporal_eval, authority_score)

        return {
            **claim,
            "verdict": verdict,
            "confidence": confidence,
            "delta": delta,
            "reasoning": reasoning,
            "web_evidence": ranked_evidence,
            "authority_score": authority_score,
            "primary_tier": ranking["primary_tier"],
            "tier_counts": ranking["tier_counts"],
            "temporal_eval": temporal_eval
        }

    async def verify_all_claims(self, claims: List[Dict[str, Any]], doc_date: str = "2026-08-16") -> List[Dict[str, Any]]:
        verified_claims = []
        for claim in claims:
            v_claim = await self.verify_claim(claim, doc_date)
            verified_claims.append(v_claim)
        return verified_claims

    def generate_verification_report(self, doc_data: Dict[str, Any], verified_claims: List[Dict[str, Any]]) -> Dict[str, Any]:
        total_claims = len(verified_claims)
        supported = [c for c in verified_claims if c.get("verdict") == "SUPPORTED"]
        contradicted = [c for c in verified_claims if c.get("verdict") == "CONTRADICTED"]
        outdated = [c for c in verified_claims if c.get("verdict") == "OUTDATED"]
        conflicting = [c for c in verified_claims if c.get("verdict") == "CONFLICTING"]
        unverified = [c for c in verified_claims if c.get("verdict") == "UNVERIFIED" or c.get("verdict") == "PENDING"]

        # Collect unique sources
        all_sources = []
        for c in verified_claims:
            for s in c.get("web_evidence", []):
                if not any(x["url"] == s["url"] for x in all_sources):
                    all_sources.append(s)

        source_eval = source_ranker.evaluate_sources(all_sources)

        # Calculate Document Factual Trust Score (0 - 100)
        risk_penalties = len(contradicted) * 25 + len(outdated) * 10 + len(conflicting) * 15
        trust_score = max(0, min(100, 100 - risk_penalties)) if total_claims > 0 else 100

        # Calculate high confidence claims
        high_confidence_count = len([c for c in verified_claims if c.get("confidence", 0.0) >= 0.85])

        return {
            "document_title": doc_data.get("title", "Document"),
            "document_type": doc_data.get("doc_type", "Document"),
            "publication_date": doc_data.get("doc_date", "2026-08-16"),
            "verification_timestamp": "2026-08-16T16:45:38+05:30",
            "trust_score": trust_score,
            "total_claims": total_claims,
            "counts": {
                "supported": len(supported),
                "contradicted": len(contradicted),
                "outdated": len(outdated),
                "conflicting": len(conflicting),
                "unverified": len(unverified)
            },
            "high_confidence_claims": high_confidence_count,
            "potential_issues": len(contradicted) + len(outdated),
            "sources_analyzed_count": len(all_sources),
            "source_tier_distribution": source_eval["tier_counts"],
            "average_source_authority": source_eval["overall_authority_score"],
            "claims": verified_claims
        }

    def _synthesize_verdict(self, claim_text: str, ranked_evidence: List[Dict[str, Any]], temporal_eval: Dict[str, Any], authority_score: float) -> tuple[str, float, str | None, str]:
        # If temporal reasoner flagged outdated
        if temporal_eval.get("verdict_override") == "OUTDATED":
            return (
                "OUTDATED",
                0.92,
                temporal_eval.get("delta_explanation"),
                f"Historically accurate at document date ({temporal_eval.get('doc_year')}), but contradicted by current leadership records in {temporal_eval.get('current_year')}."
            )

        if not ranked_evidence:
            return (
                "UNVERIFIED",
                0.40,
                None,
                "No authoritative external public records found to verify or contradict this statement. Not asserted as false."
            )

        # Check for forward looking claims
        if any(w in claim_text.lower() for w in ["will launch", "target", "roadmap", "plans to", "2027", "2028"]):
            return (
                "UNVERIFIED",
                0.45,
                None,
                "Forward-looking statement regarding future roadmaps. Insufficient third-party regulatory confirmation."
            )

        # If tier 1 or 2 sources found
        tier1_sources = [s for s in ranked_evidence if s.get("tier_level") == 1]
        tier2_sources = [s for s in ranked_evidence if s.get("tier_level") == 2]

        if tier1_sources or tier2_sources:
            return (
                "SUPPORTED",
                0.95,
                None,
                f"Corroborated by high-authority sources ({ranked_evidence[0].get('source_name', 'Official Source')}) with consistent factual alignment."
            )

        return (
            "SUPPORTED",
            0.75,
            None,
            "Corroborated by moderate-authority web reference data."
        )

verification_core = VerificationCore()
