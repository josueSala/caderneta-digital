from fastapi import Header, HTTPException
from uuid import uuid4
from app.services.data_store import store
DEMO_USERS={"admin":{"password":"admin123","role":"Administrador","name":"Administrador"},
 "coordenador":{"password":"coord123","role":"Coordenador de Turno","name":"Coordenador de Turno"},
 "direccao":{"password":"dir123","role":"Direcção","name":"Direcção"}}
sessions={}
def login(username,password):
    user=DEMO_USERS.get(username)
    if not user or user["password"]!=password: raise HTTPException(401,"Utilizador ou palavra-passe incorrectos.")
    token=str(uuid4()); sessions[token]={"token":token,"username":username,"role":user["role"],"name":user["name"]}
    return sessions[token]
def logout(token): sessions.pop(token,None)
def current_user(authorization:str|None=Header(default=None)):
    token=authorization.replace("Bearer ","") if authorization else None
    if not token or token not in sessions: raise HTTPException(401,"Sessão inválida ou expirada.")
    return sessions[token]
