from fastapi import APIRouter, Depends, HTTPException
from app.schemas.incident import IncidentCreate
from app.services.data_store import store
from app.services.auth_service import current_user
from app.core.permissions import require_roles
router=APIRouter(tags=["Ocorrências"])

@router.get("/incidents")
def list_incidents(user=Depends(current_user)):
    return {"success":True,"data":list(store.incidents.values()),"message":"Ocorrências consultadas."}

@router.post("/incidents")
def create_incident(payload:IncidentCreate,user=Depends(require_roles("Administrador","Coordenador de Turno"))):
    for sid in payload.student_ids:
        if sid not in store.students: raise HTTPException(404,f"Estudante {sid} não encontrado.")
    item=payload.model_dump(); item["id"]=store.id()
    item["student_names"]=[store.students[s]["name"] for s in item["student_ids"]]
    item["created_by"]=user["username"]
    store.incidents[item["id"]]=item
    return {"success":True,"data":item,"message":"Ocorrência registada."}

@router.get("/incidents/{incident_id}")
def detail(incident_id:str,user=Depends(current_user)):
    if incident_id not in store.incidents: raise HTTPException(404,"Ocorrência não encontrada.")
    return {"success":True,"data":store.incidents[incident_id],"message":"Detalhe consultado."}
