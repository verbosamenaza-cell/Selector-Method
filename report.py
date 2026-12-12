"""Generacion del informe PDF (reportlab)."""
from __future__ import annotations

from datetime import datetime
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from core.data import (DISCONTINUIDADES, DISTRIBUCION, ESPACIAMIENTO, FORMA, INCLINACION,
                       POTENCIA, RESISTENCIA)
from core.engine import relativo_al_mejor
from core.models import Puntaje, Yacimiento

from .charts import grafico_apilado, grafico_totales

AZUL = colors.HexColor("#1F3A5F")


def _png(fig) -> BytesIO:
    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=170)
    buf.seek(0)
    return buf


def _tabla(filas: list[list], anchos: list[float], cabecera: bool = True) -> Table:
    t = Table(filas, colWidths=anchos, repeatRows=1 if cabecera else 0)
    estilo = [("FONTSIZE", (0, 0), (-1, -1), 8.5),
              ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#B0B7C0")),
              ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
              ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F3F5F8")])]
    if cabecera:
        estilo += [("BACKGROUND", (0, 0), (-1, 0), AZUL),
                   ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                   ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")]
    t.setStyle(TableStyle(estilo))
    return t


def generar_pdf(y: Yacimiento, resultados: list[Puntaje]) -> bytes:
    """Construye el informe y devuelve los bytes del PDF."""
    estilos = getSampleStyleSheet()
    titulo = ParagraphStyle("t", parent=estilos["Title"], textColor=AZUL, fontSize=18)
    h2 = ParagraphStyle("h2", parent=estilos["Heading2"], textColor=AZUL)
    normal = estilos["Normal"]

    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=1.8 * cm, bottomMargin=1.8 * cm,
                            title="Selección del método de explotación")
    mejor = next((p for p in resultados if not p.descartado), None)
    story = [Paragraph("Selección del método de explotación minera", titulo),
             Paragraph(f"Generado el {datetime.now():%d/%m/%Y %H:%M}", normal), Spacer(1, 10)]

    resumen = (f"Método con mayor puntaje: <b>{mejor.metodo}</b> ({mejor.total} puntos)."
               if mejor else "Todos los métodos fueron descartados con las características ingresadas.")
    story += [Paragraph("Resultado", h2), Paragraph(resumen, normal), Spacer(1, 8),
              Image(_png(grafico_totales(resultados)), width=16 * cm, height=8.9 * cm)]

    story += [Paragraph("Datos ingresados", h2)]
    g = lambda d, k: d[k]  # noqa: E731
    filas = [["Parámetro", "Valor"],
             ["Forma", g(FORMA, y.forma)], ["Potencia", g(POTENCIA, y.potencia)],
             ["Inclinación", g(INCLINACION, y.inclinacion)],
             ["Distribución de leyes", g(DISTRIBUCION, y.distribucion)],
             ["Profundidad (informativa)",
              f"{y.profundidad_m:g} m" if y.profundidad_m is not None else "No indicada"]]
    for nombre, z in (("Mineral", y.mineral), ("Techo", y.techo), ("Piso", y.piso)):
        filas.append([f"{nombre}: resistencia de la roca", g(RESISTENCIA, z.resistencia)])
        filas.append([f"{nombre}: espaciamiento entre fracturas", g(ESPACIAMIENTO, z.espaciamiento)])
        filas.append([f"{nombre}: resistencia de discontinuidades",
                      g(DISCONTINUIDADES, z.discontinuidades)])
    story += [_tabla(filas, [6.5 * cm, 10.5 * cm])]

    rel = relativo_al_mejor(resultados)
    filas = [["#", "Método", "Geom.", "Mineral", "Techo", "Piso", "Total", "% del mejor", "Estado"]]
    for i, p in enumerate(resultados, 1):
        pct = f"{rel[p.metodo]:.0f} %" if rel[p.metodo] is not None else "-"
        filas.append([i, p.metodo, p.geometria, p.mineral, p.techo, p.piso, p.total, pct,
                      "Descartado" if p.descartado else "Viable"])
    story += [Spacer(1, 6), Paragraph("Ranking detallado", h2),
              _tabla(filas, [w * cm for w in (0.7, 4.6, 1.3, 1.5, 1.3, 1.2, 1.3, 2.1, 2.0)])]

    fig2 = grafico_apilado(resultados)
    if fig2 is not None:
        story += [Spacer(1, 8), Image(_png(fig2), width=16 * cm, height=8 * cm)]

    story += [Spacer(1, 8), Paragraph(
        "Nota: el método asigna puntajes de idoneidad, no probabilidades. Un valor de -49 en "
        "cualquier cuadro descarta el método. El resultado es una guía preliminar que debe "
        "complementarse con criterio técnico y económico.", normal)]
    doc.build(story)
    return buf.getvalue()
