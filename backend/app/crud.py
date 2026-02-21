from sqlalchemy.orm import Session
from . import models, schemas
from .auth import get_password_hash
from datetime import date
from typing import Optional, List
CATEGORIAS_20_PERCENT = [
"Internet",
"Energia",
"Água",
"Celular",
"Aluguel"
]
def get_user(db: Session, user_id: int):
return db.query(models.User).filter(models.User.id == user_id).first()
def get_user_by_email(db: Session, email: str):
return db.query(models.User).filter(models.User.email == email).first()
def create_user(db: Session, user: schemas.UserCreate):
hashed_password = get_password_hash(user.password)
db_user = models.User(
email=user.email,
hashed_password=hashed_password,
full_name=user.full_name,
company_name=user.company_name,
cpf_cnpj=user.cpf_cnpj
)
db.add(db_user)
db.commit()
db.refresh(db_user)
return db_user
def get_receitas(db: Session, user_id: int, skip: int = 0, limit: int = 100,
mes: Optional[int] = None, ano: Optional[int] = None):
query = db.query(models.Receita).filter(models.Receita.user_id == user_id)
plain
Copy
if ano:
    query = query.filter(models.Receita.data >= date(ano, 1, 1))
    query = query.filter(models.Receita.data <= date(ano, 12, 31))
    if mes:
        query = query.filter(models.Receita.data >= date(ano, mes, 1))
        if mes == 12:
            query = query.filter(models.Receita.data < date(ano + 1, 1, 1))
        else:
            query = query.filter(models.Receita.data < date(ano, mes + 1, 1))

return query.order_by(models.Receita.data.desc()).offset(skip).limit(limit).all()
def create_receita(db: Session, receita: schemas.ReceitaCreate, user_id: int):
db_receita = models.Receita(**receita.dict(), user_id=user_id)
db.add(db_receita)
db.commit()
db.refresh(db_receita)
return db_receita
def delete_receita(db: Session, receita_id: int, user_id: int):
receita = db.query(models.Receita).filter(
models.Receita.id == receita_id,
models.Receita.user_id == user_id
).first()
if receita:
db.delete(receita)
db.commit()
return receita
def get_despesas(db: Session, user_id: int, skip: int = 0, limit: int = 100,
mes: Optional[int] = None, ano: Optional[int] = None):
query = db.query(models.Despesa).filter(models.Despesa.user_id == user_id)
plain
Copy
if ano:
    query = query.filter(models.Despesa.data >= date(ano, 1, 1))
    query = query.filter(models.Despesa.data <= date(ano, 12, 31))
    if mes:
        query = query.filter(models.Despesa.data >= date(ano, mes, 1))
        if mes == 12:
            query = query.filter(models.Despesa.data < date(ano + 1, 1, 1))
        else:
            query = query.filter(models.Despesa.data < date(ano, mes + 1, 1))

return query.order_by(models.Despesa.data.desc()).offset(skip).limit(limit).all()
def create_despesa(db: Session, despesa: schemas.DespesaCreate, user_id: int):
if despesa.categoria in CATEGORIAS_20_PERCENT:
percentual = 20.0
else:
percentual = 100.0
plain
Copy
valor_dedutivel = despesa.valor * (percentual / 100)

db_despesa = models.Despesa(
    **despesa.dict(),
    user_id=user_id,
    valor_dedutivel=valor_dedutivel,
    percentual_deducao=percentual
)
db.add(db_despesa)
db.commit()
db.refresh(db_despesa)
return db_despesa
def delete_despesa(db: Session, despesa_id: int, user_id: int):
despesa = db.query(models.Despesa).filter(
models.Despesa.id == despesa_id,
models.Despesa.user_id == user_id
).first()
if despesa:
db.delete(despesa)
db.commit()
return despesa
def get_resumo_financeiro(db: Session, user_id: int, ano: int, mes: Optional[int] = None):
from sqlalchemy import func
plain
Copy
receitas_query = db.query(func.sum(models.Receita.valor)).filter(
    models.Receita.user_id == user_id,
    models.Receita.data >= date(ano, 1, 1),
    models.Receita.data <= date(ano, 12, 31)
)

if mes:
    receitas_query = receitas_query.filter(
        models.Receita.data >= date(ano, mes, 1),
        models.Receita.data < date(ano, mes + 1, 1) if mes < 12 else date(ano + 1, 1, 1)
    )

receitas = receitas_query.scalar() or 0

despesas_query = db.query(func.sum(models.Despesa.valor_dedutivel)).filter(
    models.Despesa.user_id == user_id,
    models.Despesa.data >= date(ano, 1, 1),
    models.Despesa.data <= date(ano, 12, 31)
)

if mes:
    despesas_query = despesas_query.filter(
        models.Despesa.data >= date(ano, mes, 1),
        models.Despesa.data < date(ano, mes + 1, 1) if mes < 12 else date(ano + 1, 1, 1)
    )

despesas = despesas_query.scalar() or 0

return {
    "receitas": float(receitas),
    "despesas": float(despesas)
}