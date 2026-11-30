# MarketMind — How I Think About the Backend

> **Backend language: Python** · FastAPI · scikit-learn · PostgreSQL/session store patterns  
> Same language as Nasaq (Python), different domain: retail analytics + AI boundary — not an ERP.

Portfolio-facing notes on the security-relevant design of MarketMind.

## Problem

An analytics API that accepts **customer CSV uploads** and offers a **Gemini assistant** needs hard boundaries:

1. Upload sessions must not leak across users or mix with the UK demo dataset
2. The LLM must never receive raw row dumps or become an exfiltration path

## Principles

```
1. Classical ML artifacts remain the source of truth — the LLM explains, it does not invent KPIs
2. Prompt path = allowlisted templates + tool aggregates only
3. Upload size, TTL, and session isolation are enforced in the API
4. Demo store and upload store never share tables in the product UI
5. CI proves API + web independently
```

## Trust boundary

```
User question
  → server plans allowlisted tools
  → tools return aggregates only (no raw CSV)
  → fixed template + safe stats → Gemini
  → explanation text back to the user
```

See short code sketches in [`examples/`](examples/).
