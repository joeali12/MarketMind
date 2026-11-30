# Example: never forward raw user text + raw rows to the model.

SAFE_TEMPLATE = """
Explain these retail KPIs in plain language.
Currency: {currency}
Orders: {orders}
Revenue: {revenue}
Top segment: {top_segment}
"""

def build_gemini_prompt(question: str, session_id: str) -> str:
    # Classify intent locally; pick allowlisted tools only.
    stats = run_allowlisted_tools(session_id, intent_of(question))
    # Raw CSV / free-form row dumps are intentionally absent.
    return SAFE_TEMPLATE.format(**stats)
