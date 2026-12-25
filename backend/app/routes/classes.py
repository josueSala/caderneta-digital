from fastapi import APIRouter, Depends, HTTPException
from app.schemas.school_class import ClassCreate
from app.services.data_store import store
from app.services.auth_service import current_user
from app.core.permissions import require_roles
router=APIRouter(tags=["Turmas"])

@router.get("/classes")
def list_classes(user=Depends(current_user)):
    return {"success":True,"data":list(store.classes.values()),"message":"Turmas consultadas."}

@router.post("/classes")
def create_class(payload:ClassCreate,user=Depends(require_roles("Administrador","Direcção"))):
    if any(c["name"].lower()==payload.name.lower() for c in store.classes.values()):
        raise HTTPException(409,"Já existe uma turma com este nome.")
    item=payload.model_dump(); item["id"]=store.id(); store.classes[item["id"]]=item
    return {"success":True,"data":item,"message":"Turma registada."}
