# Example: reject oversize uploads early (simplified).

MAX_UPLOAD_BYTES = 15 * 1024 * 1024  # 15 MB

async def read_upload(file) -> bytes:
    data = await file.read()
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="File too large")
    return data
