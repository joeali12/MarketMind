# Example: keep demo and upload stores isolated.

def get_store_dashboard(store: str, session_id: str | None):
    if store == "demo":
        return load_demo_uk_retail()          # committed sample only
    if store == "upload":
        if not session_id:
            raise HTTPException(400, "Missing upload session")
        return load_upload_session(session_id)  # never mixed with demo tables
    raise HTTPException(404, "Unknown store")
