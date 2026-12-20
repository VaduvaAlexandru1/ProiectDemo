# -*- coding: utf-8 -*-
"""Stiluri și funcții ajutătoare pentru workbook-ul Excel (stil apropiat de seminarii)."""
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter

FONT = "Aptos"
F_TITLE = Font(name=FONT, size=14, bold=True, color="1F3864")
F_SUB = Font(name=FONT, size=11, bold=True, color="1F3864")
F_HDR = Font(name=FONT, size=10, bold=True, color="1F3864")
F_NORM = Font(name=FONT, size=10)
F_BOLD = Font(name=FONT, size=10, bold=True)
F_NOTE = Font(name=FONT, size=9, italic=True, color="595959")
F_WARN = Font(name=FONT, size=10, bold=True, color="9C5700")

FILL_HDR = PatternFill("solid", fgColor="DCE6F1")
FILL_SEC = PatternFill("solid", fgColor="EAF1FB")
FILL_TOT = PatternFill("solid", fgColor="F2F2F2")
FILL_KEY = PatternFill("solid", fgColor="E2EFDA")
FILL_WARN = PatternFill("solid", fgColor="FFF2CC")

THIN = Side(style="thin", color="B4C6E7")
MED = Side(style="medium", color="8EA9DB")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
BORDER_TOTAL = Border(left=THIN, right=THIN, top=THIN, bottom=MED)

AL_L = Alignment(horizontal="left", vertical="center")
AL_C = Alignment(horizontal="center", vertical="center", wrap_text=True)
AL_R = Alignment(horizontal="right", vertical="center")
AL_WRAP = Alignment(horizontal="left", vertical="top", wrap_text=True)

FMT_INT = "#,##0"
FMT_2 = "0.00"
FMT_3 = "0.000"
FMT_4 = "0.0000"


def put(ws, row, col, value, *, font=F_NORM, fill=None, border=BORDER,
        align=None, fmt=None, bold=False):
    c = ws.cell(row=row, column=col, value=value)
    c.font = F_BOLD if (bold and font is F_NORM) else font
    if fill is not None:
        c.fill = fill
    if border is not None:
        c.border = border
    if align is not None:
        c.alignment = align
    if fmt is not None:
        c.number_format = fmt
    return c


def title(ws, text, ncols, row=1):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncols)
    c = ws.cell(row=row, column=1, value=text)
    c.font = F_TITLE
    c.alignment = AL_L
    ws.row_dimensions[row].height = 24


def note(ws, row, text, ncols, *, font=F_NOTE, fill=None, height=None, align=AL_WRAP):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncols)
    c = ws.cell(row=row, column=1, value=text)
    c.font = font
    c.alignment = align
    if fill is not None:
        for col in range(1, ncols + 1):
            ws.cell(row=row, column=col).fill = fill
    if height is not None:
        ws.row_dimensions[row].height = height
    return c


def section(ws, row, text, ncols, *, font=F_SUB, fill=FILL_SEC):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncols)
    c = ws.cell(row=row, column=1, value=text)
    c.font = font
    c.alignment = AL_L
    for col in range(1, ncols + 1):
        ws.cell(row=row, column=col).fill = fill
    ws.row_dimensions[row].height = 19
    return c


def header(ws, row, col_start, labels, *, height=32):
    for i, lab in enumerate(labels):
        put(ws, row, col_start + i, lab, font=F_HDR, fill=FILL_HDR,
            align=AL_C, border=BORDER)
    ws.row_dimensions[row].height = height


def widths(ws, mapping):
    for col, w in mapping.items():
        ws.column_dimensions[col].width = w
