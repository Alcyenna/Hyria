from fastapi.responses import RedirectResponse
from fastapi import FastAPI
from candidats import router as candidats_router
from job_description import router as job_description_router
from applications import router as applications_router
from call import router as call_router
from candidate_info import router as candidate_info_router
from elevenlabs_webhook import router as elevenlabs_router 

app = FastAPI(docs_url='/docs', redoc_url='/redoc', openapi_url='/openapi.json')

app.include_router(candidats_router, tags=["Candidats"])
app.include_router(job_description_router, tags=["Candidats"])
app.include_router(applications_router, tags=["Candidats"])
app.include_router(call_router, tags=["Candidats"])
app.include_router(candidate_info_router, tags=["Candidats"])
app.include_router(elevenlabs_router, tags=["Candidats"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

@app.get("/health", include_in_schema=False)
def health():
    return {"status": "ok"}


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

