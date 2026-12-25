from fastapi import Depends, HTTPException
from app.services.auth_service import current_user
def require_roles(*roles):
    def check(user=Depends(current_user)):
        if user["role"] not in roles: raise HTTPException(403,"Não possui permissão para esta operação.")
        return user
    return check
