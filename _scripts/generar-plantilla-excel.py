"""Genera la plantilla gratis para comparar listas de precios de pozo.

Salida: plantilla-listas-de-precios-de-pozo.xlsx en la raíz de la web (se descarga desde /listas-de-precios-de-pozo/).
Correr desde la carpeta web/:

    uv run --with xlsxwriter python _scripts/generar-plantilla-excel.py

Las 8 unidades de ejemplo son las de la demo de la home (index.html, UNITS) y las de la tabla de la landing de listas.
Son inventadas: si cambia una, cambiar las tres. Las fechas de ejemplo son fórmulas (HOY() menos N días), así
la plantilla muestra listas al día, por vencer y viejas sin importar cuándo se descarga.
"""
from datetime import date
from pathlib import Path

import xlsxwriter

SALIDA = Path(__file__).resolve().parent.parent / "plantilla-listas-de-precios-de-pozo.xlsx"
URL = "https://cmpsolutions.info/listas-de-precios-de-pozo/?utm_source=plantilla&utm_medium=excel&utm_campaign=plantilla_listas"
VERSION = "29/11/2026"

# Colores de la marca (los mismos de index.html)
INK, BLUE, YELLOW, PAPER = "#0B1020", "#2B50FF", "#FFC42E", "#F5F4EF"
OK_BG, OK, WARN_BG, WARN, BAD_BG, BAD = "#DDF3E4", "#14532D", "#FFEFC2", "#6B4A00", "#FBD9D5", "#8C1C13"
CALC_BG, MUTED = "#EEF0F6", "#4A5266"

# Comprador del ejemplo
ANTICIPO_COMPRADOR, CUOTA_COMPRADOR = 30000, 1600

# Desarrolladora, desarrollo, unidad, m², precio, anticipo %, saldo, cuotas, ajuste, días de la lista, notas
EJEMPLO = [
    ("Desarrolladora E", "Tilo Norte", "1 amb · 3°B", 40, 72000, 0.20, None, 60, "CAC", 20, "Ejemplo ficticio"),
    ("Desarrolladora C", "Patio Lapacho", "monoamb · 1°C", 32, 61000, 0.25, None, 48, "CAC", 12, "Ejemplo ficticio"),
    ("Desarrolladora A", "Torre Ceibo", "1 amb · 5°A", 38, 78000, 0.30, None, 36, "Fija en USD", 6, "Ejemplo ficticio"),
    ("Desarrolladora C", "Patio Lapacho", "2 amb · 4°A", 52, 98000, 0.25, None, 48, "CAC", 12, "Ejemplo ficticio"),
    ("Desarrolladora A", "Torre Ceibo", "2 amb · 7°B", 54, 112000, 0.30, None, 36, "Fija en USD", 6, "Ejemplo ficticio"),
    ("Desarrolladora B", "Aromo 1450", "1 amb · 2°D", 41, 84500, 0.40, None, 24, "Fija en USD", 38, "Ejemplo ficticio"),
    ("Desarrolladora D", "Jacarandá Plaza", "2 amb · 6°A", 60, 135000, 0.35, None, 30, "CAC", 52, "Ejemplo ficticio: lista vieja"),
    ("Desarrolladora B", "Aromo 1450", "2 amb · 8°C", 58, 124000, 0.40, None, 24, "Fija en USD", 38, "Ejemplo ficticio"),
]

FILAS = 300           # filas con fórmulas listas para cargar
HEAD = 5              # fila de títulos (0 = fila 1 de Excel)
PRIMERA = HEAD + 1    # primera fila de datos
ULTIMA = PRIMERA + FILAS - 1

# Columnas: (título, ancho, ayuda al seleccionar la celda)
CARGA = [
    ("Desarrolladora", 18, "Quién construye. Sirve para saber a quién pedirle la lista nueva."),
    ("Desarrollo", 17, "Nombre del emprendimiento."),
    ("Unidad", 15, "Tipología, piso y letra (ej.: 2 amb · 4°A). El stock se confirma por unidad."),
    ("m²", 7, "Metros cuadrados de la unidad."),
    ("Precio (USD)", 12, "Precio total en dólares. Si la lista viene en pesos, pasala a dólares y anotá el tipo de cambio en Notas."),
    ("Anticipo (%)", 11, "Escribilo con %: por ejemplo 30%. Si la lista da el anticipo en dólares, dividilo por el precio."),
    ("Saldo a la posesión (USD)", 13, "Lo que queda por pagar a la entrega. Si no hay saldo, dejalo vacío."),
    ("Cuotas (cantidad)", 10, "Cantidad de cuotas mensuales. 0 si se paga todo con el anticipo y el saldo."),
    ("Ajuste", 13, "Fija en USD, CAC u otro. Las cuotas con CAC se pagan en pesos y suben con el índice."),
    ("Fecha de la lista", 12, "El día de la lista, no el día que la cargaste."),
    ("Notas", 24, "Tipo de cambio, quién confirmó precio y stock, lo que haga falta."),
]
CALCULO = [
    ("USD por m²", 10),
    ("Anticipo (USD)", 12),
    ("Cuota (USD)", 11),
    ("Días de la lista", 9),
    ("Estado de la lista", 14),
    ("¿Le entra al comprador?", 22),
]


def col(n):
    return xlsxwriter.utility.xl_col_to_name(n)


def main():
    wb = xlsxwriter.Workbook(str(SALIDA))
    wb.set_properties({
        "title": "Plantilla para comparar listas de precios de pozo",
        "subject": "Listas de precios de desarrolladoras, comparables",
        "author": "CMP Solutions",
        "company": "CMP Solutions",
        "comments": "Plantilla gratis de CMP Solutions. Datos de ejemplo ficticios. https://cmpsolutions.info/listas-de-precios-de-pozo/",
        "created": date(2026, 11, 29),
    })
    wb.set_calc_mode("auto")
    fuente = {"font_name": "Arial", "font_size": 11, "font_color": INK, "valign": "vcenter"}
    F = lambda **k: wb.add_format({**fuente, **k})

    titulo = F(bold=True, font_size=18)
    sub = F(font_color=MUTED, text_wrap=True, valign="top")
    lbl = F(bold=True, align="right", indent=1)
    entrada = F(bg_color=YELLOW, bold=True, align="center", num_format='"USD "#,##0', border=1, border_color=INK)
    contador = F(bold=True, font_size=14, font_color=BLUE, align="left")
    link = F(font_color=BLUE, underline=1)
    grupo_c = F(bold=True, font_color="#FFFFFF", bg_color=INK, align="center")
    grupo_k = F(bold=True, font_color="#FFFFFF", bg_color=BLUE, align="center")
    head_c = F(bold=True, font_color="#FFFFFF", bg_color=INK, text_wrap=True, align="center", border=1, border_color="#27304F")
    head_k = F(bold=True, font_color="#FFFFFF", bg_color=BLUE, text_wrap=True, align="center", border=1, border_color="#1A33B8")
    borde = {"border": 1, "border_color": "#DCDAD0"}
    txt = F(**borde)
    num = F(num_format="#,##0", **borde)
    gen = F(num_format="General", **borde)
    pct = F(num_format="0%", **borde)
    fec = F(num_format="dd/mm/yyyy", **borde)
    c_num = F(num_format="#,##0", bg_color=CALC_BG, **borde)
    c_txt = F(bg_color=CALC_BG, **borde)

    ws = wb.add_worksheet("Listas")
    ws.hide_gridlines(2)
    ws.set_default_row(20)
    ws.set_zoom(100)

    # Encabezado de la hoja
    ws.set_row(0, 30)
    ws.write("A1", "Listas de precios de pozo, comparables", titulo)
    ws.set_row(1, 34)
    ws.merge_range("A2:Q2", "Cargá una fila por unidad en las columnas blancas; las grises se calculan solas. "
                   "Las 8 unidades de ejemplo son inventadas: borralas y cargá las tuyas. Más ayuda en la hoja «Cómo usarla».", sub)
    ws.set_row(2, 26)
    ws.merge_range("A3:B3", "Anticipo del comprador", lbl)
    ws.write_number("C3", ANTICIPO_COMPRADOR, entrada)
    ws.merge_range("D3:F3", "Cuota que puede pagar", lbl)
    ws.write_number("G3", CUOTA_COMPRADOR, entrada)
    ws.merge_range("H3:J3", "Unidades que le entran", lbl)
    ultima_q = f"Q{PRIMERA + 1}:Q{ULTIMA + 1}"
    ws.write_formula("K3", f'=COUNTIF({ultima_q},"Entra")', contador, 4)
    ws.write_url("K1", URL, link, "Plantilla gratis de CMP Solutions")

    # Grupos y títulos de columnas
    nc, nk = len(CARGA), len(CALCULO)
    ws.merge_range(HEAD - 1, 0, HEAD - 1, nc - 1, "Lo que cargás vos", grupo_c)
    ws.merge_range(HEAD - 1, nc, HEAD - 1, nc + nk - 1, "Se calcula solo: no lo pises", grupo_k)
    ws.set_row(HEAD, 36)
    for i, (t, ancho, ayuda) in enumerate(CARGA):
        ws.write(HEAD, i, t, head_c)
        ws.set_column(i, i, ancho)
    for j, (t, ancho) in enumerate(CALCULO):
        ws.write(HEAD, nc + j, t, head_k)
        ws.set_column(nc + j, nc + j, ancho)

    # Ayuda y validaciones de las columnas de carga
    rng = lambda c: (PRIMERA, c, ULTIMA, c)
    for i, (t, _, ayuda) in enumerate(CARGA):
        v = {"input_title": t[:32], "input_message": ayuda[:255]}
        if t == "m²" or t.startswith("Precio") or t.startswith("Saldo"):
            v.update(validate="decimal", criteria=">=", value=0, error_title="Revisá el número", error_message="Tiene que ser un número mayor o igual a 0, sin USD ni puntos.")
        elif t.startswith("Anticipo"):
            v.update(validate="decimal", criteria="between", minimum=0, maximum=1, error_title="Escribilo con %", error_message="Escribí el anticipo con %, por ejemplo 30%.")
        elif t.startswith("Cuotas"):
            v.update(validate="integer", criteria=">=", value=0, error_title="Revisá las cuotas", error_message="Tiene que ser un número entero: la cantidad de cuotas.")
        elif t == "Ajuste":
            v.update(validate="list", source=["Fija en USD", "CAC", "Otro"], error_type="information",
                     error_title="Ajuste", error_message="Lo más común es Fija en USD o CAC. Si es otro, aceptá y anotalo en Notas.")
        elif t.startswith("Fecha"):
            v.update(validate="date", criteria=">", value=date(2000, 1, 1), error_title="Revisá la fecha", error_message="Escribí la fecha de la lista, por ejemplo 15/11/2026.")
        else:
            v.update(validate="any")
        ws.data_validation(*rng(i), v)

    hoy = (date.today() - date(1899, 12, 30)).days  # valor guardado de HOY(); Excel y Sheets lo recalculan al abrir

    # Filas: ejemplo + vacías con fórmulas
    for k in range(FILAS):
        r = PRIMERA + k
        x = r + 1  # número de fila en Excel
        A, D, E, F_, G, H, J = (f"{c}{x}" for c in "ADEFGHJ")
        L, M, N, O, P = (f"{c}{x}" for c in "LMNOP")
        ej = EJEMPLO[k] if k < len(EJEMPLO) else None
        if ej:
            dv, des, uni, m2, precio, ant, saldo, cuotas, ajuste, dias, nota = ej
            ws.write_string(r, 0, dv, txt)
            ws.write_string(r, 1, des, txt)
            ws.write_string(r, 2, uni, txt)
            ws.write_number(r, 3, m2, gen)
            ws.write_number(r, 4, precio, num)
            ws.write_number(r, 5, ant, pct)
            ws.write_blank(r, 6, None, num) if saldo is None else ws.write_number(r, 6, saldo, num)
            ws.write_number(r, 7, cuotas, num)
            ws.write_string(r, 8, ajuste, txt)
            ws.write_formula(r, 9, f"=TODAY()-{dias}", fec, hoy - dias)
            ws.write_string(r, 10, nota, txt)
            v_ant = precio * ant
            v_cuo = (precio - v_ant - (saldo or 0)) / cuotas if cuotas else 0
            estado = "Vieja: pedila" if dias > 45 else ("Por vencer" if dias > 30 else "Al día")
            a_ok, c_ok = v_ant <= ANTICIPO_COMPRADOR, v_cuo <= CUOTA_COMPRADOR
            entra = "Entra" if a_ok and c_ok else ("Falta anticipo y cuota" if not a_ok and not c_ok else ("Falta anticipo" if not a_ok else "Cuota alta"))
            cache = [precio / m2, v_ant, v_cuo, dias, estado, entra]
        else:
            for c, fmt in zip(range(nc), [txt, txt, txt, gen, num, pct, num, num, txt, fec, txt]):
                ws.write_blank(r, c, None, fmt)
            cache = [" "] * 6  # resultado guardado en blanco para las vistas previas; al abrir, Excel y Sheets lo recalculan
        f_m2 = f'=IF(OR({E}="",{D}="",{D}=0),"",{E}/{D})'
        f_ant = f'=IF(OR({E}="",{F_}=""),"",{E}*{F_})'
        f_cuo = f'=IF(OR({E}="",{F_}="",{H}=""),"",IF({H}=0,0,({E}-{M}-{G})/{H}))'
        f_dias = f'=IF({J}="","",TODAY()-{J})'
        f_est = f'=IF({O}="","",IF({O}>45,"Vieja: pedila",IF({O}>30,"Por vencer","Al día")))'
        f_entra = (f'=IF(OR({M}="",{N}=""),"",IF(AND({M}<=$C$3,{N}<=$G$3),"Entra",'
                   f'IF(AND({M}>$C$3,{N}>$G$3),"Falta anticipo y cuota",IF({M}>$C$3,"Falta anticipo","Cuota alta"))))')
        for j, (f, fmt) in enumerate(zip([f_m2, f_ant, f_cuo, f_dias, f_est, f_entra], [c_num, c_num, c_num, c_num, c_txt, c_txt])):
            ws.write_formula(r, nc + j, f, fmt, cache[j])

    # Colores del estado de la lista y de las unidades que entran
    est = f"P{PRIMERA + 1}:P{ULTIMA + 1}"
    for valor, bg, fg in [("Al día", OK_BG, OK), ("Por vencer", WARN_BG, WARN), ("Vieja: pedila", BAD_BG, BAD)]:
        ws.conditional_format(est, {"type": "cell", "criteria": "==", "value": f'"{valor}"',
                                    "format": wb.add_format({"bg_color": bg, "font_color": fg, "bold": True})})
    ws.conditional_format(ultima_q, {"type": "cell", "criteria": "==", "value": '"Entra"',
                                     "format": wb.add_format({"bg_color": YELLOW, "font_color": INK, "bold": True})})
    ws.conditional_format(ultima_q, {"type": "cell", "criteria": "!=", "value": '"Entra"',
                                     "format": wb.add_format({"font_color": MUTED})})

    ws.autofilter(HEAD, 0, ULTIMA, nc + nk - 1)
    ws.freeze_panes(PRIMERA, 3)
    ws.set_landscape()
    ws.set_paper(9)  # A4
    ws.fit_to_pages(1, 0)
    ws.repeat_rows(HEAD)
    ws.set_footer("&LPlantilla gratis de CMP Solutions · cmpsolutions.info&RPágina &P de &N")
    ws.activate()

    # Hoja de ayuda
    ay = wb.add_worksheet("Cómo usarla")
    ay.hide_gridlines(2)
    ay.set_column("A:A", 4)
    ay.set_column("B:B", 30)
    ay.set_column("C:C", 90)
    h1 = F(bold=True, font_size=18)
    paso = F(bold=True, valign="top", text_wrap=True)
    cuerpo = F(text_wrap=True, valign="top")
    nro = F(bold=True, font_color=BLUE, font_size=14, valign="top")
    caja_t = F(bold=True, font_size=13, bg_color=INK, font_color="#FFFFFF", text_wrap=True, valign="top")
    caja = F(bg_color=INK, font_color="#D5DAEA", text_wrap=True, valign="top")
    caja_l = F(bg_color=YELLOW, font_color=INK, bold=True, underline=1, valign="vcenter")
    nota = F(font_color=MUTED, font_size=10, text_wrap=True)

    ay.set_row(0, 30)
    ay.write("B1", "Cómo usar la plantilla", h1)
    pasos = [
        ("Una fila por unidad", "Desarrolladora, desarrollo y unidad: tipología, piso y letra. El stock se confirma por unidad, no por tipología."),
        ("Precio y m², en dólares", "Si una lista viene en pesos, pasala a dólares y anotá en Notas a qué tipo de cambio."),
        ("Anticipo, con %", "Escribilo con %, por ejemplo 30%. Si la lista da el anticipo en dólares, dividilo por el precio: 25.000 / 100.000 = 25%. Ojo: para saber si le entra al comprador, al anticipo hay que sumarle reserva, sellos y gastos."),
        ("Saldo a la posesión", "Lo que queda por pagar a la entrega. Si no hay saldo, dejalo vacío. La cuota se calcula así: (precio − anticipo − saldo) ÷ cantidad de cuotas."),
        ("Cuotas y ajuste", "Cantidad de cuotas y cómo ajustan: fijas en dólares o en pesos con CAC. Las cuotas con CAC se pagan en pesos y suben con el índice; la plantilla las muestra en dólares para poder comparar."),
        ("Fecha de la lista", "El día de la lista, no el día que la cargaste. Hasta los 30 días la plantilla la marca «Al día», de 31 a 45 «Por vencer» y después «Vieja: pedila». Pedí la nueva antes de pasar un precio."),
        ("¿Qué le entra al comprador?", "Arriba de la hoja Listas, cargá el anticipo y la cuota que puede pagar. La columna «¿Le entra al comprador?» te dice qué unidades entran. Filtrá esa columna por «Entra» y tenés las opciones para mandarle."),
        ("Para comparar entre desarrolladoras", "Mirá USD por m², anticipo y cuota mensual, no el precio total. Un plan en 24 cuotas y otro en 60 no se comparan a ojo."),
    ]
    r = 2
    for i, (t, c) in enumerate(pasos, 1):
        ay.set_row(r, 48)
        ay.write_number(r, 0, i, nro)
        ay.write(r, 1, t, paso)
        ay.write(r, 2, c, cuerpo)
        r += 1
    r += 1
    ay.set_row(r, 34)
    ay.write(r, 2, f"Las columnas grises tienen fórmulas hasta la fila {ULTIMA + 1} de la hoja Listas: no las pises. "
                   "Las 8 unidades de ejemplo son inventadas (desarrollos, desarrolladoras y precios): borralas cuando cargues las tuyas.", nota)
    r += 2
    ay.set_row(r, 26)
    ay.merge_range(r, 1, r, 2, "¿Comercializás 3 o más desarrolladoras?", caja_t)
    r += 1
    ay.set_row(r, 52)
    ay.merge_range(r, 1, r, 2, "Cargar cada lista a mano y tenerlas al día lleva tiempo. Con Una Sola Lista lo hacemos nosotros: "
                               "nos mandás las listas como te llegan (Excel, PDF o foto), controlamos cada número contra el original, "
                               "guardamos el historial de precios y te avisamos qué lista pedir cuando pasa los 45 días.", caja)
    r += 1
    ay.set_row(r, 26)
    ay.merge_range(r, 1, r, 2, "", caja_l)
    ay.write_url(r, 1, URL, caja_l, "Pedí tu comparativo sin costo en cmpsolutions.info")
    r += 2
    ay.write(r, 2, f"Plantilla gratis de CMP Solutions · cmpsolutions.info · Versión del {VERSION}.", nota)

    wb.close()
    print(f"Lista: {SALIDA}")


if __name__ == "__main__":
    main()
