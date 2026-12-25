from fastapi import APIRouter, Depends
from app.schemas.auth import LoginInput
from app.services.auth_service import login, logout, current_user
from app.core.permissions import require_roles

router = APIRouter(tags=["Autenticação"])

@router.post("/auth/login")
def do_login(payload: LoginInput):
    return {"success": True, "data": login(payload.username, payload.password), "message": "Sessão iniciada."}

@router.post("/auth/logout")
def do_logout(user=Depends(current_user)):
    logout(user["token"])
    return {"success": True, "data": None, "message": "Sessão encerrada."}

@router.get("/auth/me")
def me(user=Depends(current_user)):
    return {"success": True, "data": user, "message": "Utilizador autenticado."}
