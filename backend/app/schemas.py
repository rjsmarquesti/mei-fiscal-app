from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date, datetime
from decimal import Decimal
class UserBase(BaseModel):
email: EmailStr
full_name: str
company_name: Optional[str] = None
cpf_cnpj: Optional[str] = None
class UserCreate(UserBase):
password: str
class User(UserBase):
id: int
is_active: bool
created_at: datetime
plain
Copy
class Config:
    from_attributes = True
class ReceitaBase(BaseModel):
data: date
cliente: str
servico: str
forma_pagamento: Optional[str] = None
valor: float
observacoes: Optional[str] = None
class ReceitaCreate(ReceitaBase):
pass
class Receita(ReceitaBase):
id: int
user_id: int
created_at: datetime
plain
Copy
class Config:
    from_attributes = True
class DespesaBase(BaseModel):
data: date
fornecedor: str
descricao: str
categoria: str
valor: float
class DespesaCreate(DespesaBase):
pass
class Despesa(DespesaBase):
id: int
user_id: int
valor_dedutivel: float
percentual_deducao: float
created_at: datetime
plain
Copy
class Config:
    from_attributes = True
class DashboardData(BaseModel):
receita_mensal: float
receita_anual: float
despesas_mensal: float
despesas_anual: float
lucro_bruto_mensal: float
lucro_bruto_anual: float
parcela_isenta_mensal: float
parcela_isenta_anual: float
lucro_tributavel_mensal: float
lucro_tributavel_anual: float
estimativa_ir: float
class MesData(BaseModel):
mes: int
nome_mes: str
receitas: float
despesas: float
lucro: float
class DashboardResponse(BaseModel):
resumo: DashboardData
grafico_mensal: List[MesData]
class Token(BaseModel):
access_token: str
token_type: str
class TokenData(BaseModel):
email: Optional[str] = None