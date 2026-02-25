def compare_companies(fund_a, fund_b):

    name_a = fund_a["company"]
    name_b = fund_b["company"]

    comparison = f"""
================ COMPARATIVE ANALYSIS ================

Companies Compared:
- {name_a}
- {name_b}

=== Revenue Growth Comparison ===
{name_a}: {fund_a.get("revenue_growth")}
{name_b}: {fund_b.get("revenue_growth")}

=== Profitability Comparison ===
{name_a} Profit Margin: {fund_a.get("profit_margin")}
{name_b} Profit Margin: {fund_b.get("profit_margin")}

{name_a} ROE: {fund_a.get("roe")}
{name_b} ROE: {fund_b.get("roe")}

=== Valuation Comparison ===
{name_a} PE Ratio: {fund_a.get("pe_ratio")}
{name_b} PE Ratio: {fund_b.get("pe_ratio")}

=== Strategic Insight ===
"""

    # Revenue Growth Insight
    if fund_a.get("revenue_growth") and fund_b.get("revenue_growth"):
        if fund_a["revenue_growth"] > fund_b["revenue_growth"]:
            comparison += f"{name_a} demonstrates stronger revenue momentum.\n"
        elif fund_b["revenue_growth"] > fund_a["revenue_growth"]:
            comparison += f"{name_b} demonstrates stronger revenue momentum.\n"
        else:
            comparison += "Both companies show similar revenue growth.\n"

    # Profitability Insight
    if fund_a.get("profit_margin") and fund_b.get("profit_margin"):
        if fund_a["profit_margin"] > fund_b["profit_margin"]:
            comparison += f"{name_a} is more profitable operationally.\n"
        else:
            comparison += f"{name_b} is more profitable operationally.\n"

    # Valuation Insight
    if fund_a.get("pe_ratio") and fund_b.get("pe_ratio"):
        if fund_a["pe_ratio"] < fund_b["pe_ratio"]:
            comparison += f"{name_a} appears relatively cheaper based on PE.\n"
        else:
            comparison += f"{name_b} appears relatively cheaper based on PE.\n"

    comparison += "\n======================================================"

    return comparison