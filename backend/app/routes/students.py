from fastapi import APIRouter, Depends, HTTPException
from app.schemas.student import StudentCreate
from app.services.data_store import store
from app.services.auth_service import current_user
from app.core.permissions import require_roles
router = APIRouter(tags=["Estudantes"])

@router.get("/students")
def list_students(q: str = "", user=Depends(current_user)):
    data = [s for s in store.students.values() if q.lower() in (s["name"]+" "+s["code"]+" "+s["class_name"]).lower()]
    return {"success": True, "data": data, "message": "Estudantes consultados."}

@router.post("/students")
def create_student(payload: StudentCreate, user=Depends(require_roles("Administrador","Coordenador de Turno"))):
    if payload.code in [s["code"] for s in store.students.values()]:
        raise HTTPException(409, "Já existe um estudante com este código.")
    if payload.class_id not in store.classes: raise HTTPException(404, "Turma não encontrada.")
    item = payload.model_dump()
    item.update(id=store.id(), class_name=store.classes[payload.class_id]["name"])
    store.students[item["id"]] = item
    return {"success": True, "data": item, "message": "Estudante registado."}

@router.get("/students/{student_id}")
def get_student(student_id: str, user=Depends(current_user)):
    if student_id not in store.students: raise HTTPException(404, "Estudante não encontrado.")
    return {"success": True, "data": store.students[student_id], "message": "Estudante consultado."}

@router.get("/students/{student_id}/history")
def history(student_id: str, user=Depends(current_user)):
    if student_id not in store.students: raise HTTPException(404, "Estudante não encontrado.")
    incidents = [i for i in store.incidents.values() if student_id in i["student_ids"]]
    measures = [m for m in store.measures.values() if m["student_id"] == student_id]
    timeline = [{"type":"Ocorrência","date":i["date"],"title":i["description"],"id":i["id"]} for i in incidents]
    timeline += [{"type":"Medida","date":m["date"],"title":m["description"],"status":m["status"],"id":m["id"]} for m in measures]
    timeline.sort(key=lambda x:x["date"], reverse=True)
    return {"success":True,"data":{"student":store.students[student_id],"incidents":incidents,"measures":measures,"timeline":timeline},"message":"Histórico consultado."}
