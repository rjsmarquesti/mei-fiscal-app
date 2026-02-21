from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
from .. import schemas, crud
from ..auth import get_current_active_user
from ..database import get_db
from ..models import User
router = APIRouter(prefix="/dashboard", tags=["dashboard"])
@router.get("/", response_model=schemas.DashboardResponse)
def get_dashboard(
ano: Optional[int] = None,
mes: Optional[int] = None,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_active_user)
):
if not ano:
ano = date.today().year
plain
Copy
resumo_mes = crud.get_resumo_financeiro(db, current_user.id, ano, mes)
resumo_ano = crud.get_resumo_financeiro(db, current_user.id, ano, None)

receita_mensal = resumo_mes["receitas"]
receita_anual = resumo_ano["receitas"]
despesas_mensal = resumo_mes["despesas"]
despesas_anual = resumo_ano["despesas"]

lucro_bruto_mensal = receita_mensal - despesas_mensal
lucro_bruto_anual = receita_anual - despesas_anual

parcela_isenta_mensal = receita_mensal * 0.32
parcela_isenta_anual = receita_anual * 0.32

lucro_tributavel_mensal = max(0, receita_mensal - parcela_isenta_mensal - despesas_mensal)
lucro_tributavel_anual = max(0, receita_anual - parcela_isenta_anual - despesas_anual)

estimativa_ir = calcular_ir(lucro_tributavel_anual)

grafico_mensal = []
for m in range(1, 13):
    res_m = crud.get_resumo_financeiro(db, current_user.id, ano, m)
    meses_nome = ["", "Jan", "Fev", "Mar", "Abr", "Mai", "Jun", 
                  "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
    grafico_mensal.append(schemas.MesData(
        mes=m,
        nome_mes=meses_nome[m],
        receitas=res_m["receitas"],
        despesas=res_m["despesas"],
        lucro=res_m["receitas"] - res_m["despesas"]
    ))

dashboard_data = schemas.DashboardData(
    receita_mensal=receita_mensal,
    receita_anual=receita_anual,
    despesas_mensal=despesas_mensal,
    despesas_anual=despesas_anual,
    lucro_bruto_mensal=lucro_bruto_mensal,
    lucro_bruto_anual=lucro_bruto_anual,
    parcela_isenta_mensal=parcela_isenta_mensal,
    parcela_isenta_anual=parcela_isenta_anual,
    lucro_tributavel_mensal=lucro_tributavel_mensal,
    lucro_tributavel_anual=lucro_tributavel_anual,
    estimativa_ir=estimativa_ir
)

return schemas.DashboardResponse(
    resumo=dashboard_data,
    grafico_mensal=grafico_mensal
)
def calcular_ir(base_calculo: float) -> float:
if base_calculo <= 0:
return 0
plain
Copy
if base_calculo <= 2259.20:
    return 0
elif base_calculo <= 2826.65:
    return base_calculo * 0.075 - 169.44
elif base_calculo <= 3751.05:
    return base_calculo * 0.15 - 381.44
elif base_calculo <= 4664.68:
    return base_calculo * 0.225 - 662.77
else:
    return base_calculo * 0.275 - 896.00