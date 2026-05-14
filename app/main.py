"""
EASY ENGLISH EXPLANATION:
1. What this file does: This is the heart of the project. It starts the entire FastAPI web server.
2. Connects to: documents.py, health.py, drafts.py, and edits.py inside the routes folder.
3. Why functions are used: app.include_router() is used to attach all your different APIs to the main server so they are publicly accessible.
4. Output: The running Web Server and the Swagger /docs dashboard.
5. Data Flow: Data comes directly from the User (Browser or Postman), enters here first, and automatically routes to the specific 'routes' files below.
"""
from fastapi import FastAPI
from app.api.routes import documents, health, drafts, edits

app = FastAPI(
    title="Pearson Specter AI - Document Intelligence",
    description="Take-home assessment for processing messy documents, grounded retrieval, and generating evidence-backed drafts.",
    version="1.0.0"
)

app.include_router(health.router, prefix="/health", tags=["Health"])
app.include_router(documents.router, prefix="/documents", tags=["Documents"])
app.include_router(drafts.router, prefix="/drafts", tags=["Drafts"])
app.include_router(edits.router, prefix="/edits", tags=["Edits"])
