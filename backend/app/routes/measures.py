from fastapi import APIRouter, Depends, HTTPException
from app.schemas.measure import MeasureCreate, MeasureUpdate
from app.services.data_store import store
from app.services.auth_service import current_user
from app.core.permissions import require_roles
router=APIRouter(tags=["Medidas"])

@router.get("/measures")
def list_measures(user=Depends(current_user)):
    return {"success":True,"data":list(store.measures.values()),"message":"Medidas consultadas."}

@router.post("/measures")
def create_measure(payload:MeasureCreate,user=Depends(require_roles("Administrador","Coordenador de Turno","Direcção"))):
    if payload.student_id not in store.students: raise HTTPException(404,"Estudante não encontrado.")
    if payload.incident_id and payload.incident_id not in store.incidents: raise HTTPException(404,"Ocorrência não encontrada.")
    item=payload.model_dump(); item["id"]=store.id(); item["student_name"]=store.students[item["student_id"]]["name"]
    store.measures[item["id"]]=item
    return {"success":True,"data":item,"message":"Medida registada."}

@router.patch("/measures/{measure_id}")
def update_measure(measure_id:str,payload:MeasureUpdate,user=Depends(require_roles("Administrador","Coordenador de Turno","Direcção"))):
    if measure_id not in store.measures: raise HTTPException(404,"Medida não encontrada.")
    store.measures[measure_id]["status"]=payload.status
    return {"success":True,"data":store.measures[measure_id],"message":"Estado actualizado."}
