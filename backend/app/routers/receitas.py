from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import schemas, crud
from ..auth import get_current_active_user
from ..database import get_db
from ..models import User
router = APIRouter(prefix="/receitas", tags=["receitas"])
@router.get("/", response_model=List[schemas.Receita])
def listar_receitas(
skip: int = 0,
limit: int = 100,
mes: Optional[int] = None,
ano: Optional[int] = None,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_active_user)
):
return crud.get_receitas(db, user_id=current_user.id, skip=skip, limit=limit, mes=mes, ano=ano)
@router.post("/", response_model=schemas.Receita)
def criar_receita(
receita: schemas.ReceitaCreate,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_active_user)
):
return crud.create_receita(db=db, receita=receita, user_id=current_user.id)
@router.delete("/{receita_id}")
def deletar_receita(
receita_id: int,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_active_user)
):
receita = crud.delete_receita(db, receita_id=receita_id, user_id=current_user.id)
if not receita:
raise HTTPException(status_code=404, detail="Receita não encontrada")
return {"message": "Receita deletada com sucesso"}