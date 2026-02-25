def generate_quick_summary(fundamentals):

    summary = f"""
Quick Research Summary for {fundamentals['company']}:

Market Cap: {fundamentals.get("market_cap")}
PE Ratio: {fundamentals.get("pe_ratio")}
Revenue Growth: {fundamentals.get("revenue_growth")}
Profit Margin: {fundamentals.get("profit_margin")}
ROE: {fundamentals.get("roe")}
Sector: {fundamentals.get("sector")}
Country: {fundamentals.get("country")}
"""
    return summary

def generate_deep_memo(fundamentals, user_profile=None):

    company = fundamentals.get("company")
    sector = fundamentals.get("sector")

    revenue_growth = fundamentals.get("revenue_growth")
    profit_margin = fundamentals.get("profit_margin")
    roe = fundamentals.get("roe")
    pe_ratio = fundamentals.get("pe_ratio")

    # ---------------------------
    # Load Profile Preferences
    # ---------------------------
    risk_tolerance = None
    preferred_sectors = []

    if user_profile:
        risk_tolerance = user_profile.get("risk_tolerance")
        preferred_sectors = user_profile.get("preferred_sectors", [])

    bull_case = []
    bear_case = []
    risk_flags = []
    confidence_score = 0

    # ---------------------------
    # Bullish Signals
    # ---------------------------
    if revenue_growth is not None and revenue_growth > 0:
        bull_case.append("Positive revenue growth indicates expansion potential.")
        confidence_score += 1

    if roe is not None and roe > 0.15:
        bull_case.append("Strong ROE suggests efficient capital utilization.")
        confidence_score += 1

    if profit_margin is not None and profit_margin > 0.15:
        bull_case.append("Healthy profit margin reflects operational strength.")
        confidence_score += 1

    # ---------------------------
    # Bearish Signals
    # ---------------------------
    if pe_ratio is not None and pe_ratio > 30:
        bear_case.append("High PE ratio may indicate overvaluation.")
        confidence_score -= 1

    if profit_margin is not None and profit_margin < 0.1:
        bear_case.append("Low profit margin may signal operational pressure.")
        confidence_score -= 1

    if roe is None:
        risk_flags.append("ROE data unavailable — reduces analysis confidence.")
        confidence_score -= 1

    # ---------------------------
    # Contradiction Detection
    # ---------------------------
    if revenue_growth and profit_margin:
        if revenue_growth > 0.10 and profit_margin < 0.08:
            risk_flags.append(
                "High revenue growth with weak margins may indicate unsustainable expansion."
            )
            confidence_score -= 1

    # ---------------------------
    # Profile-Based Adjustments
    # ---------------------------
    if risk_tolerance == "conservative":
        if pe_ratio and pe_ratio > 25:
            risk_flags.append("High valuation not aligned with conservative profile.")
            confidence_score -= 1

        if profit_margin and profit_margin < 0.12:
            confidence_score -= 1

    elif risk_tolerance == "aggressive":
        if revenue_growth and revenue_growth > 0.10:
            confidence_score += 1

    # ---------------------------
    # Confidence Level Mapping
    # ---------------------------
    if confidence_score >= 3:
        confidence_level = "High"
    elif confidence_score >= 0:
        confidence_level = "Medium"
    else:
        confidence_level = "Low"

    # ---------------------------
    # Executive Summary
    # ---------------------------
    summary_line = f"{company} operates in the {sector} sector."

    if user_profile and sector in preferred_sectors:
        summary_line += " This aligns with your preferred sector exposure."

    memo = f"""
=== Executive Summary ===
{summary_line}

=== Financial Performance ===
Revenue Growth: {revenue_growth}
ROE: {roe}
Profit Margin: {profit_margin}
PE Ratio: {pe_ratio}

=== Bull Thesis ===
{" ".join(bull_case) if bull_case else "No strong bullish signals identified."}

=== Bear Thesis ===
{" ".join(bear_case) if bear_case else "No strong bearish signals identified."}

=== Risk Flags / Contradictions ===
{" ".join(risk_flags) if risk_flags else "No major inconsistencies detected."}

=== Assumptions ===
- Stable macroeconomic conditions
- No major regulatory shocks
- Revenue trends continue

=== Confidence Level ===
{confidence_level}
"""

    return memo