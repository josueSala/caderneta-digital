from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from app.routes import auth, students, classes, incidents, measures, dashboard

app = FastAPI(title="Caderneta Digital do Coordenador de Turno", version="0.1.0",
              description="MVP académico com armazenamento temporário em memória.")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])
for router in (auth.router, students.router, classes.router, incidents.router,
               measures.router, dashboard.router):
    app.include_router(router, prefix="/api")

@app.get("/api/health")
def health():
    return {"success": True, "data": {"status": "ok", "storage": "memory"},
            "message": "API disponível; os dados são temporários."}

FRONTEND = Path(__file__).resolve().parents[2] / "frontend"
app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="frontend")
