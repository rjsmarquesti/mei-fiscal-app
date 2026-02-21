from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
from io import BytesIO
import csv
from .. import schemas, crud
from ..auth import get_current_active_user
from ..database import get_db
from ..models import User, Receita, Despesa
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
router = APIRouter(prefix="/relatorios", tags=["relatorios"])
@router.get("/mensal/pdf")
def relatorio_mensal_pdf(
ano: int,
mes: int,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_active_user)
):
receitas = crud.get_receitas(db, current_user.id, mes=mes, ano=ano)
despesas = crud.get_despesas(db, current_user.id, mes=mes, ano=ano)
plain
Copy
buffer = BytesIO()
doc = SimpleDocTemplate(buffer, pagesize=A4)
elements = []

styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=16,
    textColor=colors.HexColor('#1e40af'),
    spaceAfter=30,
    alignment=1
)

meses = ["", "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
         "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
elements.append(Paragraph(f"Relatório Mensal - {meses[mes]}/{ano}", title_style))
elements.append(Spacer(1, 20))

elements.append(Paragraph("RECEITAS", styles['Heading2']))
receitas_data = [["Data", "Cliente", "Serviço", "Valor"]]
total_receitas = 0

for r in receitas:
    receitas_data.append([
        r.data.strftime("%d/%m/%Y"),
        r.cliente[:30],
        r.servico[:25],
        f"R$ {r.valor:,.2f}"
    ])
    total_receitas += r.valor

receitas_data.append(["", "", "TOTAL:", f"R$ {total_receitas:,.2f}"])

t_receitas = Table(receitas_data, colWidths=[1*inch, 2*inch, 2*inch, 1.2*inch])
t_receitas.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#dbeafe')),
    ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey)
]))
elements.append(t_receitas)
elements.append(Spacer(1, 20))

elements.append(Paragraph("DESPESAS DEDUTÍVEIS", styles['Heading2']))
despesas_data = [["Data", "Fornecedor", "Categoria", "Valor", "Dedutível"]]
total_despesas = 0

for d in despesas:
    despesas_data.append([
        d.data.strftime("%d/%m/%Y"),
        d.fornecedor[:25],
        d.categoria,
        f"R$ {d.valor:,.2f}",
        f"R$ {d.valor_dedutivel:,.2f}"
    ])
    total_despesas += d.valor_dedutivel

despesas_data.append(["", "", "TOTAL:", "", f"R$ {total_despesas:,.2f}"])

t_despesas = Table(despesas_data, colWidths=[0.9*inch, 1.8*inch, 1.3*inch, 1*inch, 1*inch])
t_despesas.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#dc2626')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#fee2e2')),
    ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey)
]))
elements.append(t_despesas)
elements.append(Spacer(1, 30))

lucro = total_receitas - total_despesas
parcela_isenta = total_receitas * 0.32
lucro_trib = max(0, total_receitas - parcela_isenta - total_despesas)

resumo_data = [
    ["RESUMO DO MÊS", ""],
    ["Total Receitas:", f"R$ {total_receitas:,.2f}"],
    ["Total Despesas:", f"R$ {total_despesas:,.2f}"],
    ["Lucro Bruto:", f"R$ {lucro:,.2f}"],
    ["Parcela Isenta (32%):", f"R$ {parcela_isenta:,.2f}"],
    ["Lucro Tributável:", f"R$ {lucro_trib:,.2f}"]
]

t_resumo = Table(resumo_data, colWidths=[3*inch, 2*inch])
t_resumo.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#059669')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
    ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f0fdf4'))
]))
elements.append(t_resumo)

doc.build(elements)
pdf = buffer.getvalue()
buffer.close()

return Response(
    content=pdf,
    media_type="application/pdf",
    headers={"Content-Disposition": f"attachment; filename=relatorio_{mes}_{ano}.pdf"}
)
@router.get("/anual/excel")
def relatorio_anual_excel(
ano: int,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_active_user)
):
wb = openpyxl.Workbook()
plain
Copy
ws_receitas = wb.active
ws_receitas.title = "Receitas"

headers = ["Data", "Cliente", "Serviço", "Forma Pagamento", "Valor", "Observações"]
ws_receitas.append(headers)

for cell in ws_receitas[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="1E40AF", end_color="1E40AF", fill_type="solid")
    cell.alignment = Alignment(horizontal="center")

receitas = db.query(Receita).filter(
    Receita.user_id == current_user.id,
    Receita.data >= date(ano, 1, 1),
    Receita.data <= date(ano, 12, 31)
).all()

for r in receitas:
    ws_receitas.append([
        r.data,
        r.cliente,
        r.servico,
        r.forma_pagamento or "",
        r.valor,
        r.observacoes or ""
    ])

for row in ws_receitas.iter_rows(min_row=2, max_col=5, max_row=ws_receitas.max_row):
    row[4].number_format = 'R$ #,##0.00'

ws_despesas = wb.create_sheet("Despesas")
headers_desp = ["Data", "Fornecedor", "Descrição", "Categoria", "Valor Total", "% Ded.", "Valor Dedutível"]
ws_despesas.append(headers_desp)

for cell in ws_despesas[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="DC2626", end_color="DC2626", fill_type="solid")
    cell.alignment = Alignment(horizontal="center")

despesas = db.query(Despesa).filter(
    Despesa.user_id == current_user.id,
    Despesa.data >= date(ano, 1, 1),
    Despesa.data <= date(ano, 12, 31)
).all()

for d in despesas:
    ws_despesas.append([
        d.data,
        d.fornecedor,
        d.descricao,
        d.categoria,
        d.valor,
        d.percentual_deducao,
        d.valor_dedutivel
    ])

for row in ws_despesas.iter_rows(min_row=2, max_row=ws_despesas.max_row):
    row[4].number_format = 'R$ #,##0.00'
    row[6].number_format = 'R$ #,##0.00'

ws_resumo = wb.create_sheet("Resumo IR")
ws_resumo.append(["RESUMO PARA DECLARAÇÃO DE IRPF", ""])
ws_resumo.append([])

from ..routers.dashboard import calcular_ir

resumo_ano = crud.get_resumo_financeiro(db, current_user.id, ano, None)
receita_total = resumo_ano["receitas"]
despesas_total = resumo_ano["despesas"]
lucro_bruto = receita_total - despesas_total
parcela_isenta = receita_total * 0.32
lucro_trib = max(0, receita_total - parcela_isenta - despesas_total)
ir_devido = calcular_ir(lucro_trib)

dados_resumo = [
    ["Receita Bruta Anual:", receita_total],
    ["Despesas Dedutíveis:", despesas_total],
    ["Lucro Bruto:", lucro_bruto],
    ["Parcela Isenta MEI (32%):", parcela_isenta],
    ["Lucro Tributável:", lucro_trib],
    ["Estimativa IR Devido:", ir_devido]
]

for label, valor in dados_resumo:
    ws_resumo.append([label, valor])

for row in ws_resumo.iter_rows(min_row=1, max_row=1):
    for cell in row:
        cell.font = Font(bold=True, size=14)

for row in ws_resumo.iter_rows(min_row=4, max_col=2, max_row=ws_resumo.max_row):
    row[0].font = Font(bold=True)
    row[1].number_format = 'R$ #,##0.00'

for ws in [ws_receitas, ws_despesas, ws_resumo]:
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width

buffer = BytesIO()
wb.save(buffer)
buffer.seek(0)

return Response(
    content=buffer.getvalue(),
    media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    headers={"Content-Disposition": f"attachment; filename=relatorio_anual_{ano}.xlsx"}
)
@router.get("/csv")
def exportar_csv(
tipo: str,
ano: int,
db: Session = Depends(get_db),
current_user: User = Depends(get_current_active_user)
):
output = BytesIO()
writer = csv.writer(output)
plain
Copy
if tipo == "receitas":
    writer.writerow(["Data", "Cliente", "Serviço", "Forma Pagamento", "Valor", "Observações"])
    receitas = db.query(Receita).filter(
        Receita.user_id == current_user.id,
        Receita.data >= date(ano, 1, 1),
        Receita.data <= date(ano, 12, 31)
    ).all()
    for r in receitas:
        writer.writerow([
            r.data.strftime("%Y-%m-%d"),
            r.cliente,
            r.servico,
            r.forma_pagamento or "",
            r.valor,
            r.observacoes or ""
        ])
else:
    writer.writerow(["Data", "Fornecedor", "Descrição", "Categoria", "Valor", "% Deducao", "Valor Dedutivel"])
    despesas = db.query(Despesa).filter(
        Despesa.user_id == current_user.id,
        Despesa.data >= date(ano, 1, 1),
        Despesa.data <= date(ano, 12, 31)
    ).all()
    for d in despesas:
        writer.writerow([
            d.data.strftime("%Y-%m-%d"),
            d.fornecedor,
            d.descricao,
            d.categoria,
            d.valor,
            d.percentual_deducao,
            d.valor_dedutivel
        ])

output.seek(0)
return Response(
    content=output.getvalue(),
    media_type="text/csv",
    headers={"Content-Disposition": f"attachment; filename={tipo}_{ano}.csv"}
)