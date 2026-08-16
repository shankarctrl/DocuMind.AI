from typing import List, Dict, Any
from app.core.reliability_rules import evaluate_source_reliability

class SourceRanker:
    """Ranks and aggregates reliability across multi-source evidence sets."""

    def evaluate_sources(self, sources: List[Dict[str, Any]]) -> Dict[str, Any]:
        if not sources:
            return {
                "overall_authority_score": 0.0,
                "tier_counts": {"Tier 1": 0, "Tier 2": 0, "Tier 3": 0, "Tier 4": 0},
                "primary_tier": "None",
                "ranked_sources": []
            }

        ranked_sources = []
        tier_counts = {"Tier 1": 0, "Tier 2": 0, "Tier 3": 0, "Tier 4": 0}
        total_weight = 0.0

        for src in sources:
            url_or_domain = src.get("url") or src.get("domain", "")
            eval_res = evaluate_source_reliability(url_or_domain)
            
            # Enrich source item with reliability metrics
            enriched_src = {
                **src,
                "domain": eval_res["domain"],
                "tier": eval_res["tier"],
                "tier_level": eval_res["tier_level"],
                "reliability_label": eval_res["reliability_label"],
                "weight": eval_res["weight"],
                "badge": eval_res["badge"],
                "color": eval_res["color"],
                "is_authoritative": eval_res["is_authoritative"]
            }
            ranked_sources.append(enriched_src)

            t_key = f"Tier {eval_res['tier_level']}"
            tier_counts[t_key] = tier_counts.get(t_key, 0) + 1
            total_weight += eval_res["weight"]

        # Sort sources with highest weight first
        ranked_sources.sort(key=lambda s: s["weight"], reverse=True)

        avg_score = round(total_weight / len(sources), 2)
        primary_tier = ranked_sources[0]["tier"] if ranked_sources else "Unknown"

        return {
            "overall_authority_score": avg_score,
            "tier_counts": tier_counts,
            "primary_tier": primary_tier,
            "ranked_sources": ranked_sources
        }

source_ranker = SourceRanker()
