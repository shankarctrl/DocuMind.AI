import re
from urllib.parse import urlparse
from typing import Dict, Any, Tuple

# Comprehensive database of authoritative domains and source categories
DOMAIN_RULES: Dict[str, Dict[str, Any]] = {
    # TIER 1: VERY HIGH (0.95 - 1.0) - Official Government, Registries, Peer-Reviewed, Official Org Roots
    "sec.gov": {"tier": "Tier 1: Government & Regulatory", "weight": 0.98, "badge": "Gov / SEC Registry", "color": "#10b981"},
    "mca.gov.in": {"tier": "Tier 1: Government & Regulatory", "weight": 0.98, "badge": "Gov Registry", "color": "#10b981"},
    "fda.gov": {"tier": "Tier 1: Government & Regulatory", "weight": 0.98, "badge": "Gov Regulator", "color": "#10b981"},
    "who.int": {"tier": "Tier 1: International Official", "weight": 0.96, "badge": "Intl Org", "color": "#10b981"},
    "iso.org": {"tier": "Tier 1: Standards Body", "weight": 0.95, "badge": "Standards Body", "color": "#10b981"},
    "nature.com": {"tier": "Tier 1: Peer-Reviewed Scientific", "weight": 0.97, "badge": "Peer-Reviewed Journal", "color": "#10b981"},
    "ieee.org": {"tier": "Tier 1: Peer-Reviewed Scientific", "weight": 0.96, "badge": "Scientific Archive", "color": "#10b981"},
    "acm.org": {"tier": "Tier 1: Peer-Reviewed Scientific", "weight": 0.96, "badge": "Scientific Archive", "color": "#10b981"},
    "arxiv.org": {"tier": "Tier 1: Scientific Preprint", "weight": 0.92, "badge": "Academic Research", "color": "#10b981"},
    "ncbi.nlm.nih.gov": {"tier": "Tier 1: Medical Archive", "weight": 0.98, "badge": "NIH / PubMed", "color": "#10b981"},
    "sciencedirect.com": {"tier": "Tier 1: Peer-Reviewed Scientific", "weight": 0.96, "badge": "Peer-Reviewed", "color": "#10b981"},

    # TIER 2: HIGH (0.80 - 0.94) - Major Global Financial & Reputable News
    "reuters.com": {"tier": "Tier 2: Major News Agency", "weight": 0.92, "badge": "Global Wire Agency", "color": "#3b82f6"},
    "bloomberg.com": {"tier": "Tier 2: Financial Intelligence", "weight": 0.92, "badge": "Financial Intelligence", "color": "#3b82f6"},
    "ft.com": {"tier": "Tier 2: Major Financial News", "weight": 0.91, "badge": "Financial Times", "color": "#3b82f6"},
    "wsj.com": {"tier": "Tier 2: Major Financial News", "weight": 0.90, "badge": "Wall Street Journal", "color": "#3b82f6"},
    "apnews.com": {"tier": "Tier 2: Major News Agency", "weight": 0.91, "badge": "Associated Press", "color": "#3b82f6"},
    "bbc.com": {"tier": "Tier 2: Reputable Broadcaster", "weight": 0.89, "badge": "Reputable Media", "color": "#3b82f6"},
    "economist.com": {"tier": "Tier 2: Global Analytical News", "weight": 0.88, "badge": "Global Publication", "color": "#3b82f6"},
    "forbes.com": {"tier": "Tier 2: Business Publication", "weight": 0.83, "badge": "Business Press", "color": "#3b82f6"},
    "crunchbase.com": {"tier": "Tier 2: Verified Corporate DB", "weight": 0.87, "badge": "Corporate DB", "color": "#3b82f6"},
    "pitchbook.com": {"tier": "Tier 2: Market Intelligence", "weight": 0.87, "badge": "Market Intelligence", "color": "#3b82f6"},
    "statista.com": {"tier": "Tier 2: Verified Statistics DB", "weight": 0.85, "badge": "Statistics DB", "color": "#3b82f6"},

    # TIER 3: MODERATE (0.50 - 0.79) - Encyclopedic, Tech Media, Community Verified
    "wikipedia.org": {"tier": "Tier 3: Encyclopedia", "weight": 0.74, "badge": "Encyclopedia", "color": "#f59e0b"},
    "wikidata.org": {"tier": "Tier 3: Structured Knowledge Base", "weight": 0.76, "badge": "Knowledge Graph", "color": "#f59e0b"},
    "theverge.com": {"tier": "Tier 3: Tech Media", "weight": 0.72, "badge": "Tech News", "color": "#f59e0b"},
    "techcrunch.com": {"tier": "Tier 3: Tech Media", "weight": 0.78, "badge": "Tech News", "color": "#f59e0b"},
    "wired.com": {"tier": "Tier 3: Tech Magazine", "weight": 0.73, "badge": "Tech Magazine", "color": "#f59e0b"},
    "github.com": {"tier": "Tier 3: Developer Repository", "weight": 0.70, "badge": "Open Source Repo", "color": "#f59e0b"},

    # TIER 4: LOW (0.10 - 0.49) - Social Media, Uncurated Forums, Self-Published Blogs
    "reddit.com": {"tier": "Tier 4: Social Forum", "weight": 0.35, "badge": "User Forum", "color": "#ef4444"},
    "quora.com": {"tier": "Tier 4: Q&A Forum", "weight": 0.30, "badge": "Q&A Community", "color": "#ef4444"},
    "twitter.com": {"tier": "Tier 4: Social Media", "weight": 0.25, "badge": "Social Post", "color": "#ef4444"},
    "x.com": {"tier": "Tier 4: Social Media", "weight": 0.25, "badge": "Social Post", "color": "#ef4444"},
    "facebook.com": {"tier": "Tier 4: Social Media", "weight": 0.20, "badge": "Social Post", "color": "#ef4444"},
    "blogspot.com": {"tier": "Tier 4: Unverified Blog", "weight": 0.30, "badge": "Personal Blog", "color": "#ef4444"},
    "wordpress.com": {"tier": "Tier 4: Unverified Blog", "weight": 0.32, "badge": "Personal Blog", "color": "#ef4444"}
}

def extract_domain(url_or_domain: str) -> str:
    """Extract clean domain name from URL or string."""
    if not url_or_domain:
        return ""
    if url_or_domain.startswith("http://") or url_or_domain.startswith("https://"):
        parsed = urlparse(url_or_domain)
        domain = parsed.netloc.lower()
    else:
        domain = url_or_domain.lower().split("/")[0]
    
    # Remove 'www.'
    if domain.startswith("www."):
        domain = domain[4:]
    return domain

def evaluate_source_reliability(url_or_domain: str, is_official_company_domain: bool = False) -> Dict[str, Any]:
    """
    Evaluates source reliability based on top-level domain, known authority registries,
    and verified corporate origins.
    """
    domain = extract_domain(url_or_domain)
    
    # Check official company domain rule
    if is_official_company_domain or "official" in url_or_domain.lower() or "investor." in domain or "ir." in domain:
        return {
            "domain": domain or "official-primary-source",
            "tier_level": 1,
            "tier": "Tier 1: Official Corporate / Investor Relations",
            "weight": 0.96,
            "reliability_label": "Very High",
            "badge": "Official Company Source",
            "color": "#10b981",
            "is_authoritative": True
        }
    
    # Exact or sub-domain lookup
    for known_domain, rule in DOMAIN_RULES.items():
        if domain == known_domain or domain.endswith("." + known_domain):
            weight = rule["weight"]
            tier_level = 1 if weight >= 0.90 else (2 if weight >= 0.80 else (3 if weight >= 0.50 else 4))
            label = "Very High" if weight >= 0.90 else ("High" if weight >= 0.80 else ("Moderate" if weight >= 0.50 else "Low"))
            return {
                "domain": domain,
                "tier_level": tier_level,
                "tier": rule["tier"],
                "weight": weight,
                "reliability_label": label,
                "badge": rule["badge"],
                "color": rule["color"],
                "is_authoritative": weight >= 0.80
            }
            
    # TLD pattern matching
    if domain.endswith(".gov") or ".gov." in domain or domain.endswith(".mil"):
        return {
            "domain": domain,
            "tier_level": 1,
            "tier": "Tier 1: Government Agency",
            "weight": 0.98,
            "reliability_label": "Very High",
            "badge": "Government Authority",
            "color": "#10b981",
            "is_authoritative": True
        }
    elif domain.endswith(".edu") or domain.endswith(".ac.uk") or ".edu." in domain:
        return {
            "domain": domain,
            "tier_level": 1,
            "tier": "Tier 1: Academic Institution",
            "weight": 0.94,
            "reliability_label": "Very High",
            "badge": "Academic Research",
            "color": "#10b981",
            "is_authoritative": True
        }
    elif domain.endswith(".org"):
        return {
            "domain": domain,
            "tier_level": 3,
            "tier": "Tier 3: Non-Profit / Public Org",
            "weight": 0.68,
            "reliability_label": "Moderate",
            "badge": "Public Organization",
            "color": "#f59e0b",
            "is_authoritative": False
        }
        
    # Default unclassified commercial or general web domain
    return {
        "domain": domain or "web-source",
        "tier_level": 3,
        "tier": "Tier 3: General Web Source",
        "weight": 0.60,
        "reliability_label": "Moderate",
        "badge": "Standard Web Publication",
        "color": "#64748b",
        "is_authoritative": False
    }
