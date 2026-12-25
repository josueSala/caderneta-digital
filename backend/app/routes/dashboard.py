from fastapi import APIRouter, Depends
from app.services.data_store import store
from app.services.auth_service import current_user
router=APIRouter(tags=["Dashboard"])

@router.get("/dashboard")
def dashboard(user=Depends(current_user)):
    incidents=sorted(store.incidents.values(),key=lambda x:x["date"],reverse=True)
    measures=list(store.measures.values())
    return {"success":True,"data":{"students":len(store.students),"classes":len(store.classes),
      "incidents":len(incidents),"pending":sum(m["status"]=="Pendente" for m in measures),
      "completed":sum(m["status"]=="Cumprida" for m in measures),
      "recent_incidents":incidents[:5],"recent_measures":measures[-5:]},
      "message":"Indicadores calculados a partir dos dados da API."}
