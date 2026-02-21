from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import schemas, crud
from ..auth import get_current_active_user
from ..database import get_db
from ..models import User
router = APIRouter(prefix="/despesas", tags=["despesas"])
@router.get("/", response_model=List[schemas.Despesa])
def listar_despesas(
skip: int = 0,
limit: int = 100,
mes: Optional[int] = None,
ano: Optional[int] = None,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_active_user)
):
return crud.get_despesas(db, user_id=current_user.id, skip=skip, limit=limit, mes=mes, ano=ano)
@router.post("/", response_model=schemas.Despesa)
def criar_despesa(
despesa: schemas.DespesaCreate,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_active_user)
):
return crud.create_despesa(db=db, despesa=despesa, user_id=current_user.id)
@router.delete("/{despesa_id}")
def deletar_despesa(
despesa_id: int,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_active_user)
):
despesa = crud.delete_despesa(db, despesa_id=despesa_id, user_id=current_user.id)
if not despesa:
raise HTTPException(status_code=404, detail="Despesa não encontrada")
return {"message": "Despesa deletada com sucesso"}