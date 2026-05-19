from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import vitals

app = FastAPI(title="Healthcare Patient Risk Monitor API")

# CORS – allow Angular dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(vitals.router, prefix="/api/vitals", tags=["Vitals"])


@app.get("/")
def root():
    return {"message": "Healthcare Patient Risk Monitor API is running"}
