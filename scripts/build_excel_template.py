from __future__ import annotations

import csv
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.formatting.rule import CellIsRule, FormulaRule


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "templates"
OUTPUT_FILE = TEMPLATE_DIR / "customer_order_control_tower.xlsx"


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def parse_date(value: str | None) -> datetime | None:
    if not value:
        return None
    return datetime.strptime(value, "%Y-%m-%d")


def month_key(value: str | None) -> str:
    parsed = parse_date(value)
    return parsed.strftime("%Y-%m") if parsed else ""


def unique_values(rows: list[dict[str, str]], field: str) -> list[str]:
    values = {row[field] for row in rows if row.get(field)}
    return sorted(values)


def style_header(ws, row: int = 1) -> None:
    fill = PatternFill("solid", fgColor="183B66")
    font = Font(color="FFFFFF", bold=True)
    for cell in ws[row]:
        if cell.value is not None:
            cell.fill = fill
            cell.font = font
            cell.alignment = Alignment(horizontal="center", vertical="center")


def set_column_widths(ws, factor: float = 1.1, minimum: int = 10, maximum: int = 34) -> None:
    for column_cells in ws.columns:
        values = [len(str(cell.value)) for cell in column_cells if cell.value is not None]
        if not values:
            continue
        width = min(max(max(values) * factor, minimum), maximum)
        ws.column_dimensions[column_cells[0].column_letter].width = width


def add_table(ws, name: str, start_row: int, start_col: int, end_row: int, end_col: int) -> None:
    table = Table(displayName=name, ref=f"{ws.cell(start_row, start_col).coordinate}:{ws.cell(end_row, end_col).coordinate}")
    style = TableStyleInfo(name="TableStyleMedium2", showFirstColumn=False, showLastColumn=False, showRowStripes=True, showColumnStripes=False)
    table.tableStyleInfo = style
    ws.add_table(table)


def write_rows(ws, headers: list[str], rows: list[list[str]], start_row: int = 1, start_col: int = 1) -> None:
    for index, header in enumerate(headers, start=start_col):
        ws.cell(start_row, index, header)
    for row_index, row in enumerate(rows, start=start_row + 1):
        for col_index, value in enumerate(row, start=start_col):
            ws.cell(row_index, col_index, value)


def build_workbook() -> None:
    orders = read_csv_rows(TEMPLATE_DIR / "sample_orders.csv")
    events = read_csv_rows(TEMPLATE_DIR / "sample_events.csv")
    rules = read_csv_rows(TEMPLATE_DIR / "decision_rules.csv")

    wb = Workbook()
    wb.remove(wb.active)

    ws_readme = wb.create_sheet("00_Readme")
    ws_orders = wb.create_sheet("01_Orders")
    ws_events = wb.create_sheet("02_Events")
    ws_dimensions = wb.create_sheet("03_Dimensions")
    ws_rules = wb.create_sheet("04_Rules")
    ws_model = wb.create_sheet("05_Model")
    ws_kpi = wb.create_sheet("06_KPI")
    ws_pivots = wb.create_sheet("07_Pivots")
    ws_dashboard = wb.create_sheet("08_Dashboard")
    ws_decision = wb.create_sheet("09_Decision_Table")

    thin = Side(style="thin", color="D9E2F3")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    # 00_Readme
    ws_readme["A1"] = "Customer Order Control Tower"
    ws_readme["A1"].font = Font(bold=True, size=16, color="183B66")
    ws_readme["A3"] = "Classeur starter pour le pilotage des commandes clients en contexte supply-chain aéronautique."
    ws_readme["A5"] = "Mode d'emploi"
    ws_readme["A5"].font = Font(bold=True, color="183B66")
    for idx, line in enumerate([
        "1. Importer les CSV fournis dans les onglets de données.",
        "2. Utiliser l'onglet 05_Model pour les colonnes calculées.",
        "3. Consulter 06_KPI et 08_Dashboard pour le pilotage quotidien.",
        "4. Exploiter 09_Decision_Table pour prioriser les actions du jour.",
    ], start=6):
        ws_readme[f"A{idx}"] = line
    ws_readme["A11"] = "Date de génération"
    ws_readme["B11"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    ws_readme.freeze_panes = "A3"
    set_column_widths(ws_readme, minimum=18, maximum=90)

    # 01_Orders
    order_headers = list(orders[0].keys())
    order_rows = [list(row.values()) for row in orders]
    write_rows(ws_orders, order_headers, order_rows)
    ws_orders.freeze_panes = "A2"
    ws_orders.auto_filter.ref = f"A1:S{len(orders) + 1}"
    add_table(ws_orders, "tbl_Orders", 1, 1, len(orders) + 1, len(order_headers))
    style_header(ws_orders)
    for row in range(2, len(orders) + 2):
        ws_orders[f"I{row}"].border = border
        ws_orders[f"J{row}"].border = border
        ws_orders[f"K{row}"].border = border
    set_column_widths(ws_orders)
    ws_orders.conditional_formatting.add(
        f"I2:I{len(orders) + 1}",
        FormulaRule(formula=['$I2="En retard"'], fill=PatternFill("solid", fgColor="F4CCCC")),
    )
    ws_orders.conditional_formatting.add(
        f"J2:J{len(orders) + 1}",
        FormulaRule(formula=['$J2="P1"'], fill=PatternFill("solid", fgColor="EA9999")),
    )
    ws_orders.conditional_formatting.add(
        f"K2:K{len(orders) + 1}",
        FormulaRule(formula=['$K2="Ouverte"'], fill=PatternFill("solid", fgColor="FCE5CD")),
    )

    # 02_Events
    event_headers = list(events[0].keys())
    event_rows = [list(row.values()) for row in events]
    write_rows(ws_events, event_headers, event_rows)
    ws_events.freeze_panes = "A2"
    ws_events.auto_filter.ref = f"A1:H{len(events) + 1}"
    add_table(ws_events, "tbl_Events", 1, 1, len(events) + 1, len(event_headers))
    style_header(ws_events)
    set_column_widths(ws_events)

    # 03_Dimensions
    dimensions = {
        "Clients": unique_values(orders, "Client"),
        "Programmes": unique_values(orders, "Programme"),
        "Charges_d_affaires": unique_values(orders, "Chargé d'affaires"),
        "Transport": unique_values(orders, "Transport"),
        "Causes_retard": sorted({row["Cause du retard"] for row in orders if row["Cause du retard"]}),
    }
    col = 1
    for title, values in dimensions.items():
        ws_dimensions.cell(1, col, title)
        for idx, value in enumerate(values, start=2):
            ws_dimensions.cell(idx, col, value)
        col += 2
    style_header(ws_dimensions)
    set_column_widths(ws_dimensions)

    # 04_Rules
    rule_headers = list(rules[0].keys())
    rule_rows = [list(row.values()) for row in rules]
    write_rows(ws_rules, rule_headers, rule_rows)
    ws_rules.freeze_panes = "A2"
    add_table(ws_rules, "tbl_Rules", 1, 1, len(rules) + 1, len(rule_headers))
    style_header(ws_rules)
    set_column_widths(ws_rules)

    # 05_Model
    model_headers = order_headers + ["Mois_demandé", "Retard_cat", "Alerte", "Est_P1", "Est_RMA_ouverte", "COLLAB_faible"]
    write_rows(ws_model, model_headers, order_rows)
    for row in range(2, len(orders) + 2):
        ws_model[f"T{row}"] = f'=TEXT(F{row},"yyyy-mm")'
        ws_model[f"U{row}"] = f'=IF(M{row}=0,"Aucun",IF(M{row}<=3,"1 à 3 jours",IF(M{row}<=7,"4 à 7 jours","> 7 jours")))'
        ws_model[f"V{row}"] = f'=IF(Q{row}>=75,"Rouge",IF(Q{row}>=50,"Orange",IF(Q{row}>=30,"Jaune","Vert")))'
        ws_model[f"W{row}"] = f'=IF(J{row}="P1",1,0)'
        ws_model[f"X{row}"] = f'=IF(K{row}="Ouverte",1,0)'
        ws_model[f"Y{row}"] = f'=IF(L{row}<60,1,0)'
    ws_model.freeze_panes = "A2"
    style_header(ws_model)
    set_column_widths(ws_model)

    # 06_KPI
    kpis = [
        ("OTD", f'=COUNTIFS(\'05_Model\'!I2:I{len(orders) + 1},"Clos",\'05_Model\'!M2:M{len(orders) + 1},0)/COUNTA(\'05_Model\'!A2:A{len(orders) + 1})'),
        ("Commandes ouvertes", f'=COUNTIF(\'05_Model\'!I2:I{len(orders) + 1},"Ouvert")+COUNTIF(\'05_Model\'!I2:I{len(orders) + 1},"En retard")'),
        ("Commandes en retard", f'=COUNTIF(\'05_Model\'!I2:I{len(orders) + 1},"En retard")'),
        ("Retard moyen", f'=AVERAGEIF(\'05_Model\'!M2:M{len(orders) + 1},">0")'),
        ("ESCAL P1", f'=COUNTIF(\'05_Model\'!J2:J{len(orders) + 1},"P1")'),
        ("ESCAL P2", f'=COUNTIF(\'05_Model\'!J2:J{len(orders) + 1},"P2")'),
        ("ESCAL P3", f'=COUNTIF(\'05_Model\'!J2:J{len(orders) + 1},"P3")'),
        ("RMA ouvertes", f'=COUNTIF(\'05_Model\'!K2:K{len(orders) + 1},"Ouverte")'),
        ("COLLAB moyen", f'=AVERAGE(\'05_Model\'!L2:L{len(orders) + 1})/100'),
        ("IRM", f'=AVERAGEIF(\'05_Model\'!M2:M{len(orders) + 1},">0")'),
    ]
    ws_kpi["A1"] = "KPI"
    ws_kpi["B1"] = "Valeur"
    style_header(ws_kpi)
    for idx, (label, formula) in enumerate(kpis, start=2):
        ws_kpi[f"A{idx}"] = label
        ws_kpi[f"B{idx}"] = formula
    ws_kpi["D1"] = "Lecture"
    ws_kpi["E1"] = "Valeur"
    style_header(ws_kpi, row=1)
    monthly_counts = Counter(month_key(row["Date promise"]) for row in orders)
    monthly_late = Counter(month_key(row["Date promise"]) for row in orders if row["Statut"] == "En retard")
    row = 2
    for month in sorted(monthly_counts):
        ws_kpi[f"D{row}"] = month
        ws_kpi[f"E{row}"] = monthly_late.get(month, 0) / monthly_counts[month]
        row += 1
    set_column_widths(ws_kpi)

    # 07_Pivots
    ws_pivots["A1"] = "Mois"
    ws_pivots["B1"] = "OTD"
    ws_pivots["D1"] = "Client"
    ws_pivots["E1"] = "Commandes en retard"
    ws_pivots["G1"] = "Cause du retard"
    ws_pivots["H1"] = "Nombre"
    style_header(ws_pivots)
    months = sorted({month_key(row["Date promise"]) for row in orders if month_key(row["Date promise"])})
    for idx, month in enumerate(months, start=2):
        total = sum(1 for row in orders if month_key(row["Date promise"]) == month)
        on_time = sum(1 for row in orders if month_key(row["Date promise"]) == month and row["Statut"] == "Clos" and row["Retard_jours"] == "0")
        ws_pivots[f"A{idx}"] = month
        ws_pivots[f"B{idx}"] = on_time / total if total else 0
    client_late = Counter(row["Client"] for row in orders if row["Statut"] == "En retard")
    for idx, client in enumerate(sorted(client_late), start=2):
        ws_pivots[f"D{idx}"] = client
        ws_pivots[f"E{idx}"] = client_late[client]
    cause_counts = Counter(row["Cause du retard"] for row in orders if row["Cause du retard"] and row["Cause du retard"] != "Aucun")
    for idx, cause in enumerate(sorted(cause_counts), start=2):
        ws_pivots[f"G{idx}"] = cause
        ws_pivots[f"H{idx}"] = cause_counts[cause]
    set_column_widths(ws_pivots)

    # 08_Dashboard
    ws_dashboard["A1"] = "Customer Order Control Tower"
    ws_dashboard["A1"].font = Font(size=18, bold=True, color="183B66")
    ws_dashboard["A3"] = "Bandeau KPI"
    ws_dashboard["A3"].font = Font(bold=True, color="183B66")
    card_refs = [("B3", "=\'06_KPI\'!B2", "OTD"), ("D3", "=\'06_KPI\'!B3", "Ouvertes"), ("F3", "=\'06_KPI\'!B4", "En retard"), ("H3", "=\'06_KPI\'!B8", "RMA"), ("J3", "=\'06_KPI\'!B7", "P3")]
    for cell, formula, label in card_refs:
        ws_dashboard[cell] = label
        ws_dashboard[cell].font = Font(bold=True, color="FFFFFF")
        ws_dashboard[cell].fill = PatternFill("solid", fgColor="183B66")
        ws_dashboard[cell].alignment = Alignment(horizontal="center")
        value_cell = ws_dashboard[cell].offset(row=1, column=0)
        value_cell.value = formula
        value_cell.font = Font(size=14, bold=True, color="C9DAF8")
        value_cell.fill = PatternFill("solid", fgColor="EAF2F8")
        value_cell.alignment = Alignment(horizontal="center")

    line = LineChart()
    line.title = "OTD mensuel"
    line.y_axis.title = "OTD"
    line.x_axis.title = "Mois"
    data = Reference(ws_pivots, min_col=2, min_row=1, max_row=len(months) + 1)
    cats = Reference(ws_pivots, min_col=1, min_row=2, max_row=len(months) + 1)
    line.add_data(data, titles_from_data=True)
    line.set_categories(cats)
    line.height = 7
    line.width = 12
    ws_dashboard.add_chart(line, "A6")

    bar = BarChart()
    bar.type = "bar"
    bar.title = "Commandes en retard par client"
    bar.y_axis.title = "Client"
    bar.x_axis.title = "Nombre"
    data = Reference(ws_pivots, min_col=5, min_row=1, max_row=1 + len(client_late))
    cats = Reference(ws_pivots, min_col=4, min_row=2, max_row=1 + len(client_late))
    bar.add_data(data, titles_from_data=True)
    bar.set_categories(cats)
    bar.height = 7
    bar.width = 12
    ws_dashboard.add_chart(bar, "H6")

    pie = PieChart()
    pie.title = "Causes principales de retard"
    data = Reference(ws_pivots, min_col=8, min_row=1, max_row=1 + len(cause_counts))
    cats = Reference(ws_pivots, min_col=7, min_row=2, max_row=1 + len(cause_counts))
    pie.add_data(data, titles_from_data=True)
    pie.set_categories(cats)
    pie.height = 7
    pie.width = 10
    pie.dataLabels = DataLabelList()
    pie.dataLabels.showPercent = True
    ws_dashboard.add_chart(pie, "A22")
    set_column_widths(ws_dashboard)

    # 09_Decision_Table
    decision_headers = ["Client", "OF", "Référence", "Programme", "ESCAL", "Statut", "Retard_jours", "COLLAB_pct", "IRM", "RMA", "Date promise", "Date demandée", "Priorité", "Action recommandée"]
    sorted_orders = sorted(orders, key=lambda row: (-int(row["Score_criticité"]), -int(row["Retard_jours"]), row["Client"]))
    decision_rows = []
    for row in sorted_orders:
        decision_rows.append([
            row["Client"], row["OF"], row["Référence"], row["Programme"], row["ESCAL"], row["Statut"], row["Retard_jours"], row["COLLAB_pct"], row["Retard_jours"], row["RMA"], row["Date promise"], row["Date demandée"], row["Priorité"], row["Action recommandée"],
        ])
    write_rows(ws_decision, decision_headers, decision_rows)
    add_table(ws_decision, "tbl_Decision", 1, 1, len(decision_rows) + 1, len(decision_headers))
    ws_decision.freeze_panes = "A2"
    style_header(ws_decision)
    set_column_widths(ws_decision)
    ws_decision.conditional_formatting.add(
        f"E2:E{len(decision_rows) + 1}",
        FormulaRule(formula=['$E2="P1"'], fill=PatternFill("solid", fgColor="EA9999")),
    )
    ws_decision.conditional_formatting.add(
        f"G2:G{len(decision_rows) + 1}",
        CellIsRule(operator="greaterThan", formula=["7"], fill=PatternFill("solid", fgColor="F4CCCC")),
    )

    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.save(OUTPUT_FILE)


if __name__ == "__main__":
    build_workbook()