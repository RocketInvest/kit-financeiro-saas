#!/usr/bin/env python3
"""Gera planilha/modelo-financeiro-saas.xlsx (planilha modelo gratuita).
Uso: pip install openpyxl && python3 planilha/gerar_planilha.py
As fórmulas são recalculadas quando o arquivo é aberto no Excel, LibreOffice ou Google Sheets.
Valores de exemplo: "SaaS Exemplo", empresa FICTÍCIA usada nos guias do site."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "modelo-financeiro-saas.xlsx")
MONTHS = 12
COLS = [get_column_letter(3 + i) for i in range(MONTHS)]  # C..N

F = "Arial"
BLUE = Font(name=F, color="0000FF")
BLACK = Font(name=F)
GREEN = Font(name=F, color="008000")
BOLD = Font(name=F, bold=True)
TITLE = Font(name=F, bold=True, size=14)
HEAD = Font(name=F, bold=True, color="FFFFFF")
HEAD_FILL = PatternFill("solid", fgColor="1DBC57")
INPUT_FILL = PatternFill("solid", fgColor="FFFF00")
TOTAL_FILL = PatternFill("solid", fgColor="F3F4F6")
THIN = Border(top=Side(style="thin", color="BBBBBB"))
BRL = '"R$" #,##0;("R$" #,##0);"-"'
PCT = '0.0%;(0.0%);"-"'
INT = '#,##0;(#,##0);"-"'
MULT = '0.0"x";(0.0"x");"-"'
MESES = '0.0;(0.0);"-"'

wb = Workbook()

def sheet(name, title, subtitle):
    ws = wb.create_sheet(name)
    ws["A1"] = title; ws["A1"].font = TITLE
    ws["A2"] = subtitle; ws["A2"].font = Font(name=F, italic=True, color="555555")
    ws.column_dimensions["A"].width = 44
    ws.column_dimensions["B"].width = 16
    for c in COLS: ws.column_dimensions[c].width = 13
    return ws

def month_header(ws, row=4):
    ws.cell(row=row, column=1, value="Linha").font = HEAD
    ws.cell(row=row, column=2, value="Unidade").font = HEAD
    for i, c in enumerate(COLS):
        ws[f"{c}{row}"] = f"Mês {i + 1}"
        ws[f"{c}{row}"].font = HEAD
        ws[f"{c}{row}"].alignment = Alignment(horizontal="center")
    for col in range(1, 3 + MONTHS):
        ws.cell(row=row, column=col).fill = HEAD_FILL
    ws.freeze_panes = f"C{row + 1}"

def line(ws, row, label, unit, formula_fn, fmt, font=BLACK, total=False, inp=False):
    ws.cell(row=row, column=1, value=label).font = BOLD if total else BLACK
    ws.cell(row=row, column=2, value=unit).font = Font(name=F, color="555555")
    for i, c in enumerate(COLS):
        cell = ws[f"{c}{row}"]
        cell.value = formula_fn(i, c)
        cell.number_format = fmt
        cell.font = BOLD if total and font is BLACK else font
        if inp: cell.fill = INPUT_FILL
        if total:
            cell.fill = TOTAL_FILL; cell.border = THIN
    if total:
        ws.cell(row=row, column=1).fill = TOTAL_FILL
        ws.cell(row=row, column=2).fill = TOTAL_FILL

prev = lambda c: get_column_letter(ord(c) - ord("A"))  # coluna anterior (C->B não usada)

# ---------------- Leia-me ----------------
ws = wb.active; ws.title = "Leia-me"
ws.column_dimensions["A"].width = 110
rows = [
    ("Modelo financeiro para SaaS B2B — Bel", TITLE),
    ("Planilha gratuita da Bel (www.belfin.com.br) com caixa, runway, DRE gerencial e métricas de SaaS em 12 meses.", BLACK),
    ("", BLACK),
    ("Como usar", BOLD),
    ("1. Preencha a aba Premissas (células amarelas com texto azul).", BLACK),
    ("2. Na aba Métricas SaaS, preencha mês a mês clientes novos, cancelados e os movimentos de MRR (células amarelas).", BLACK),
    ("3. As abas Fluxo e Runway e DRE SaaS são calculadas automaticamente. Não digite sobre as fórmulas (texto preto).", BLACK),
    ("", BLACK),
    ("Legenda de cores", BOLD),
    ("Texto azul com fundo amarelo: entrada para você preencher.", BLUE),
    ("Texto preto: fórmula calculada nesta aba.", BLACK),
    ("Texto verde: valor puxado de outra aba.", GREEN),
    ("", BLACK),
    ("Valores de exemplo", BOLD),
    ("Os números já preenchidos são da \"SaaS Exemplo\", uma empresa FICTÍCIA usada nos guias do site. Não representam clientes reais nem médias de mercado.", BLACK),
    ("A alíquota de 6% sobre a receita é hipotética. Use a alíquota do seu regime tributário (MEI, Simples Nacional, Lucro Presumido) com orientação do seu contador.", BLACK),
    ("", BLACK),
    ("Simplificações deste modelo", BOLD),
    ("• A receita recorrente recebida no mês é o MRR do início do mês (assinaturas cobradas e pagas no mês). Inadimplência e contratos anuais pagos antecipadamente não são modelados.", BLACK),
    ("• Despesas mensais vêm das Premissas e se repetem todo mês. Para variar um mês, substitua a fórmula daquele mês pelo valor.", BLACK),
    ("• A DRE é gerencial e usa os mesmos valores do caixa; ela não substitui a contabilidade oficial.", BLACK),
    ("• Fórmulas: churn = cancelados ÷ clientes no início; NRR = (MRR inicial + expansão − contração − cancelado) ÷ MRR inicial; LTV = ARPA × margem bruta ÷ churn; payback = CAC ÷ (ARPA × margem bruta); burn multiple = burn líquido ÷ ARR líquido novo.", BLACK),
    ("", BLACK),
    ("Guias relacionados: www.belfin.com.br/guias/ · Calculadora de runway: www.belfin.com.br/calculadora-runway/", BLACK),
    ("Quer esses números atualizados sem planilha? A Bel calcula caixa, runway, DRE e métricas de SaaS a partir dos seus extratos: app.belfin.com.br", BOLD),
]
for i, (text, font) in enumerate(rows, start=1):
    ws.cell(row=i, column=1, value=text).font = font
    ws.cell(row=i, column=1).alignment = Alignment(wrap_text=True, vertical="top")

# ---------------- Premissas ----------------
ws = sheet("Premissas", "Premissas", "Preencha as células amarelas. Valores de exemplo: SaaS Exemplo (fictícia).")
ws.column_dimensions["C"].width = 70
premissas = [
    # row, label, value, fmt, note
    (4, "Caixa inicial (saldo de todas as contas)", 500000, BRL, "Exemplo fictício."),
    (5, "MRR no início do Mês 1", 40000, BRL, "Exemplo fictício: 100 clientes × R$ 400."),
    (6, "Clientes pagantes no início do Mês 1", 100, INT, "Exemplo fictício."),
    (7, "Receita não recorrente por mês (implantação, serviços)", 0, BRL, "Fica fora do MRR."),
    (8, "Alíquota de impostos sobre a receita", 0.06, PCT, "Hipotética. Use a do seu regime tributário."),
    (9, "Folha e pró-labore por mês", 60000, BRL, "Exemplo fictício."),
    (10, "Ferramentas e nuvem por mês (custo direto do produto)", 8000, BRL, "Entra como custo direto na DRE."),
    (11, "Marketing e vendas por mês", 5000, BRL, "Usado no CAC."),
    (12, "Administrativo e contabilidade por mês", 3000, BRL, "Exemplo fictício."),
]
ws["A3"] = "Premissa"; ws["B3"] = "Valor"; ws["C3"] = "Observação"
for c in ("A3", "B3", "C3"):
    ws[c].font = HEAD; ws[c].fill = HEAD_FILL
for r, label, val, fmt, note in premissas:
    ws[f"A{r}"] = label; ws[f"A{r}"].font = BLACK
    ws[f"B{r}"] = val; ws[f"B{r}"].font = BLUE; ws[f"B{r}"].fill = INPUT_FILL; ws[f"B{r}"].number_format = fmt
    ws[f"C{r}"] = note; ws[f"C{r}"].font = Font(name=F, color="555555")

# ---------------- Métricas SaaS ----------------
M = "'Métricas SaaS'"
ws = sheet("Métricas SaaS", "Métricas SaaS", "Preencha as linhas amarelas mês a mês. As demais são calculadas.")
month_header(ws)
ex = {"novos": 8, "cancel": 3, "mrr_novo": 3200, "exp": 800, "contr": 400, "mrr_cancel": 1200}
line(ws, 5, "Clientes no início do mês", "clientes", lambda i, c: "=Premissas!$B$6" if i == 0 else f"={COLS[i-1]}8", INT, GREEN if True else BLACK)
for i, c in enumerate(COLS[1:], start=1): ws[f"{c}5"].font = BLACK
line(ws, 6, "Clientes novos", "clientes", lambda i, c: ex["novos"], INT, BLUE, inp=True)
line(ws, 7, "Clientes cancelados", "clientes", lambda i, c: ex["cancel"], INT, BLUE, inp=True)
line(ws, 8, "Clientes no fim do mês", "clientes", lambda i, c: f"={c}5+{c}6-{c}7", INT, total=True)
line(ws, 9, "MRR inicial", "R$", lambda i, c: "=Premissas!$B$5" if i == 0 else f"={COLS[i-1]}14", BRL, GREEN)
for c in COLS[1:]: ws[f"{c}9"].font = BLACK
line(ws, 10, "MRR novo (clientes novos)", "R$", lambda i, c: ex["mrr_novo"], BRL, BLUE, inp=True)
line(ws, 11, "MRR de expansão (upgrades)", "R$", lambda i, c: ex["exp"], BRL, BLUE, inp=True)
line(ws, 12, "MRR de contração (downgrades)", "R$", lambda i, c: ex["contr"], BRL, BLUE, inp=True)
line(ws, 13, "MRR cancelado (churn)", "R$", lambda i, c: ex["mrr_cancel"], BRL, BLUE, inp=True)
line(ws, 14, "MRR final", "R$", lambda i, c: f"={c}9+{c}10+{c}11-{c}12-{c}13", BRL, total=True)
line(ws, 15, "Churn de clientes", "%", lambda i, c: f"=IF({c}5=0,0,{c}7/{c}5)", PCT)
line(ws, 16, "NRR (retenção líquida de receita)", "%", lambda i, c: f"=IF({c}9=0,0,({c}9+{c}11-{c}12-{c}13)/{c}9)", PCT)
line(ws, 17, "GRR (retenção bruta de receita)", "%", lambda i, c: f"=IF({c}9=0,0,({c}9-{c}12-{c}13)/{c}9)", PCT)
line(ws, 18, "ARPA (MRR final ÷ clientes no fim)", "R$", lambda i, c: f"=IF({c}8=0,0,{c}14/{c}8)", BRL)
line(ws, 19, "Custo de vendas e marketing", "R$", lambda i, c: f"='Fluxo e Runway'!{c}11", BRL, GREEN)
line(ws, 20, "CAC", "R$", lambda i, c: f"=IF({c}6=0,0,{c}19/{c}6)", BRL)
line(ws, 21, "Margem bruta", "%", lambda i, c: f"='DRE SaaS'!{c}12", PCT, GREEN)
line(ws, 22, "LTV (ARPA × margem bruta ÷ churn)", "R$", lambda i, c: f"=IF({c}15=0,0,{c}18*{c}21/{c}15)", BRL)
line(ws, 23, "LTV:CAC", "x", lambda i, c: f"=IF({c}20=0,0,{c}22/{c}20)", MULT)
line(ws, 24, "Payback de CAC", "meses", lambda i, c: f"=IF({c}18*{c}21<=0,0,{c}20/({c}18*{c}21))", MESES)
line(ws, 25, "Burn líquido", "R$", lambda i, c: f"='Fluxo e Runway'!{c}17", BRL, GREEN)
line(ws, 26, "ARR líquido novo ((MRR final − inicial) × 12)", "R$", lambda i, c: f"=({c}14-{c}9)*12", BRL)
line(ws, 27, "Burn multiple (burn líquido ÷ ARR líquido novo)", "x", lambda i, c: f"=IF({c}26<=0,0,{c}25/{c}26)", MULT)
ws["A29"] = "Indicadores mostram \"-\" quando o denominador é zero (por exemplo, LTV sem churn ou burn multiple sem crescimento)."
ws["A29"].font = Font(name=F, italic=True, color="555555")

# ---------------- Fluxo e Runway ----------------
ws = sheet("Fluxo e Runway", "Fluxo de caixa e runway (12 meses)", "Calculado a partir das Premissas e das Métricas SaaS.")
month_header(ws)
line(ws, 5, "Saldo inicial", "R$", lambda i, c: "=Premissas!$B$4" if i == 0 else f"={COLS[i-1]}16", BRL, GREEN)
for c in COLS[1:]: ws[f"{c}5"].font = BLACK
line(ws, 6, "Receita recorrente recebida (MRR inicial do mês)", "R$", lambda i, c: f"={M}!{c}9", BRL, GREEN)
line(ws, 7, "Receita não recorrente", "R$", lambda i, c: "=Premissas!$B$7", BRL, GREEN)
line(ws, 8, "Total de entradas", "R$", lambda i, c: f"={c}6+{c}7", BRL, total=True)
line(ws, 9, "Folha e pró-labore", "R$", lambda i, c: "=Premissas!$B$9", BRL, GREEN)
line(ws, 10, "Ferramentas e nuvem", "R$", lambda i, c: "=Premissas!$B$10", BRL, GREEN)
line(ws, 11, "Marketing e vendas", "R$", lambda i, c: "=Premissas!$B$11", BRL, GREEN)
line(ws, 12, "Administrativo e contabilidade", "R$", lambda i, c: "=Premissas!$B$12", BRL, GREEN)
line(ws, 13, "Impostos sobre a receita", "R$", lambda i, c: f"={c}8*Premissas!$B$8", BRL)
line(ws, 14, "Total de saídas", "R$", lambda i, c: f"=SUM({c}9:{c}13)", BRL, total=True)
line(ws, 15, "Resultado de caixa do mês", "R$", lambda i, c: f"={c}8-{c}14", BRL)
line(ws, 16, "Saldo final", "R$", lambda i, c: f"={c}5+{c}15", BRL, total=True)
line(ws, 17, "Burn líquido (consumo de caixa)", "R$", lambda i, c: f"=MAX(0,-{c}15)", BRL)
line(ws, 18, "Runway no ritmo do mês (saldo final ÷ burn)", "meses", lambda i, c: f"=IF({c}17=0,0,{c}16/{c}17)", MESES)
line(ws, 19, "Caixa negativo? (1 = sim)", "flag", lambda i, c: f"=IF({c}16<0,1,0)", INT)
line(ws, 20, "Mês com resultado de caixa positivo? (1 = sim)", "flag", lambda i, c: f"=IF({c}15>=0,1,0)", INT)
ws["A22"] = "Resumo"; ws["A22"].font = BOLD
ws["A23"] = "Primeiro mês com caixa negativo"; ws["B23"] = '=IFERROR(INDEX($C$4:$N$4,MATCH(1,$C$19:$N$19,0)),"Não zera em 12 meses")'
ws["A24"] = "Primeiro mês com resultado de caixa positivo (break-even de caixa)"; ws["B24"] = '=IFERROR(INDEX($C$4:$N$4,MATCH(1,$C$20:$N$20,0)),"Não ocorre em 12 meses")'
ws["A25"] = "Saldo ao fim do Mês 12"; ws["B25"] = "=N16"; ws["B25"].number_format = BRL
ws["A26"] = "Runway no ritmo do Mês 1 (caixa inicial ÷ burn do Mês 1)"; ws["B26"] = "=IF(C17=0,0,Premissas!B4/C17)"; ws["B26"].number_format = MESES
for r in range(23, 27):
    ws[f"A{r}"].font = BLACK; ws[f"B{r}"].font = BOLD
ws.column_dimensions["B"].width = 24
ws["A28"] = "Runway \"-\" significa que não há consumo de caixa no mês."
ws["A28"].font = Font(name=F, italic=True, color="555555")

# ---------------- DRE SaaS ----------------
FR = "'Fluxo e Runway'"
ws = sheet("DRE SaaS", "DRE gerencial (12 meses)", "Visão gerencial a partir dos mesmos valores do caixa. Não substitui a contabilidade oficial.")
month_header(ws)
line(ws, 5, "Receita recorrente (assinaturas)", "R$", lambda i, c: f"={FR}!{c}6", BRL, GREEN)
line(ws, 6, "Receita não recorrente", "R$", lambda i, c: f"={FR}!{c}7", BRL, GREEN)
line(ws, 7, "Receita bruta", "R$", lambda i, c: f"={c}5+{c}6", BRL, total=True)
line(ws, 8, "(−) Impostos sobre a receita", "R$", lambda i, c: f"=-{FR}!{c}13", BRL, GREEN)
line(ws, 9, "Receita líquida", "R$", lambda i, c: f"={c}7+{c}8", BRL, total=True)
line(ws, 10, "(−) Custos diretos: ferramentas e nuvem", "R$", lambda i, c: f"=-{FR}!{c}10", BRL, GREEN)
line(ws, 11, "Lucro bruto", "R$", lambda i, c: f"={c}9+{c}10", BRL, total=True)
line(ws, 12, "Margem bruta (lucro bruto ÷ receita líquida)", "%", lambda i, c: f"=IF({c}9=0,0,{c}11/{c}9)", PCT)
line(ws, 13, "(−) Marketing e vendas", "R$", lambda i, c: f"=-{FR}!{c}11", BRL, GREEN)
line(ws, 14, "(−) Folha e pró-labore", "R$", lambda i, c: f"=-{FR}!{c}9", BRL, GREEN)
line(ws, 15, "(−) Administrativo e contabilidade", "R$", lambda i, c: f"=-{FR}!{c}12", BRL, GREEN)
line(ws, 16, "Resultado operacional", "R$", lambda i, c: f"={c}11+{c}13+{c}14+{c}15", BRL, total=True)
line(ws, 17, "Margem operacional (resultado ÷ receita líquida)", "%", lambda i, c: f"=IF({c}9=0,0,{c}16/{c}9)", PCT)
ws["A19"] = "Toda a folha foi agrupada numa linha. Se quiser, separe a parte de suporte e operação do produto como custo direto para uma margem bruta mais precisa."
ws["A19"].font = Font(name=F, italic=True, color="555555")

for s in wb.worksheets:
    s.sheet_view.showGridLines = s.title != "Leia-me"
wb.calculation.fullCalcOnLoad = True  # Excel/Sheets recalculam ao abrir
os.makedirs(os.path.dirname(OUT), exist_ok=True)
wb.save(OUT)
print(OUT)
