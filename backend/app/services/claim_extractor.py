import re
import uuid
from typing import List, Dict, Any

class ClaimExtractor:
    """Extracts atomic, verifiable factual claims from document text and tables."""

    def extract_claims(self, doc_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        # If pre-injected claims exist (e.g. from benchmark sample dataset), return them
        if "injected_claims" in doc_data and doc_data["injected_claims"]:
            return doc_data["injected_claims"]

        claims = []
        pages = doc_data.get("pages", [])

        for page in pages:
            page_num = page.get("page_number", 1)
            text = page.get("text", "")
            
            # Extract sentence candidates
            sentences = self._split_into_verifiable_sentences(text)
            
            for sentence in sentences:
                claim_type = self._classify_claim_type(sentence)
                if claim_type:
                    claim_id = f"claim-{uuid.uuid4().hex[:8]}"
                    claims.append({
                        "claim_id": claim_id,
                        "text": sentence.strip(),
                        "claim_type": claim_type,
                        "page_number": page_num,
                        "anchor_snippet": sentence.strip()[:120] + ("..." if len(sentence) > 120 else ""),
                        "verdict": "PENDING",
                        "confidence": 0.0,
                        "web_evidence": []
                    })

        return claims

    def _split_into_verifiable_sentences(self, text: str) -> List[str]:
        # Clean lines and split on full stops followed by capital letters
        raw_lines = [line.strip() for line in text.split("\n") if len(line.strip()) > 20]
        sentences = []

        for line in raw_lines:
            sub_sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9])', line)
            for s in sub_sentences:
                cleaned = s.strip()
                # Keep if contains actionable entity/number/date
                if len(cleaned) > 25 and any(char.isdigit() for char in cleaned) or any(k in cleaned.lower() for k in ["founded", "ceo", "revenue", "headquarters", "registered", "patent", "enrolled", "acquired", "gstin", "director"]):
                    sentences.append(cleaned)
        return sentences

    def _classify_claim_type(self, sentence: str) -> str | None:
        s_lower = sentence.lower()
        if any(w in s_lower for w in ["founded in", "established in", "born in", "since 19", "since 20"]):
            return "Temporal / Founding"
        elif any(w in s_lower for w in ["revenue", "$", "₹", "billion", "million", "operating income", "net profit", "subtotal"]):
            return "Financial / Revenue"
        elif any(w in s_lower for w in ["employs", "employees", "headcount", "workforce", "participants", "enrolled"]):
            return "Statistical / Workforce"
        elif any(w in s_lower for w in ["ceo", "cto", "cfo", "director", "founder", "appointed", "president", "lead scientist"]):
            return "Entity / Leadership"
        elif any(w in s_lower for w in ["gstin", "pan", "cin", "ein", "registration no", "protocol", "nct0"]):
            return "Identifier / Registry"
        elif any(w in s_lower for w in ["will launch", "plans to", "target by", "scheduled for", "roadmap"]):
            return "Forward-Looking / Roadmap"
        elif any(w in s_lower for w in ["efficacy", "reduction in", "statistically significant", "p <", "clinical trial"]):
            return "Statistical / Clinical"
        elif any(char.isdigit() for char in sentence):
            return "Numerical / Quantitative"
        return "Factual / Entity"

claim_extractor = ClaimExtractor()
