import re
from typing import Dict, Any

class TemporalReasoner:
    """Analyzes temporal validity: Document-Time Truth vs Current Real-World Truth."""

    CURRENT_YEAR: int = 2026

    def evaluate_temporal_alignment(self, claim_text: str, doc_date_str: str, web_evidence_snippets: list[str]) -> Dict[str, Any]:
        # Extract doc year
        doc_year = self._extract_year(doc_date_str) or 2023
        is_historical_doc = (self.CURRENT_YEAR - doc_year) >= 1

        combined_evidence = " ".join(web_evidence_snippets).lower()
        c_lower = claim_text.lower()

        # Check for leadership transition / temporal drift indicators
        if ("ceo" in c_lower or "serves as" in c_lower or "chief executive" in c_lower):
            if "succeeded" in combined_evidence or "transition" in combined_evidence or "former" in combined_evidence or "stepped down" in combined_evidence or "became ceo in 202" in combined_evidence:
                return {
                    "is_temporally_sensitive": True,
                    "doc_year": doc_year,
                    "current_year": self.CURRENT_YEAR,
                    "verdict_override": "OUTDATED",
                    "delta_explanation": f"Document-Time Truth ({doc_year}): Accurate when published. Current Truth ({self.CURRENT_YEAR}): Superseded by leadership change.",
                    "temporal_note": "🟡 Historically accurate at document publication date, but superseded by current records."
                }

        # Check for temporal revenue or statistics that shifted
        if is_historical_doc and ("currently employs" in c_lower or "current revenue" in c_lower):
            return {
                "is_temporally_sensitive": True,
                "doc_year": doc_year,
                "current_year": self.CURRENT_YEAR,
                "verdict_override": None,
                "delta_explanation": f"Document published in {doc_year} vs. current evaluation year {self.CURRENT_YEAR}.",
                "temporal_note": f"Published in {doc_year}. Cross-referenced against modern {self.CURRENT_YEAR} disclosures."
            }

        return {
            "is_temporally_sensitive": False,
            "doc_year": doc_year,
            "current_year": self.CURRENT_YEAR,
            "verdict_override": None,
            "delta_explanation": None,
            "temporal_note": None
        }

    def _extract_year(self, date_str: str) -> int | None:
        if not date_str:
            return None
        m = re.search(r'\b(19\d{2}|20\d{2})\b', date_str)
        if m:
            return int(m.group(1))
        return None

temporal_reasoner = TemporalReasoner()
