"""Graficos de barras (matplotlib) reutilizados por la app y el PDF."""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

from core.models import Puntaje  # noqa: E402

C_MEJOR, C_VIABLE, C_DESCARTADO = "#1B7F4C", "#5B7C99", "#C0392B"
C_COMPONENTES = {"Geometría": "#34495E", "Mineral": "#2E86C1",
                 "Techo": "#F39C12", "Piso": "#8E6E53"}


def grafico_totales(resultados: list[Puntaje]) -> Figure:
    """Barras horizontales con el puntaje total; mejor en verde, descartados en rojo."""
    datos = list(reversed(resultados))  # el mejor queda arriba
    mejor = next((p.metodo for p in resultados if not p.descartado), None)
    colores = [C_DESCARTADO if p.descartado else C_MEJOR if p.metodo == mejor else C_VIABLE
               for p in datos]
    fig, ax = plt.subplots(figsize=(9, 5))
    barras = ax.barh([p.metodo for p in datos], [p.total for p in datos], color=colores)
    for barra, p in zip(barras, datos):
        x = p.total
        ax.text(x + (1 if x >= 0 else -1), barra.get_y() + barra.get_height() / 2,
                str(x), va="center", ha="left" if x >= 0 else "right", fontsize=9)
    ax.axvline(0, color="#444", linewidth=0.8)
    ax.set_xlabel("Puntaje total")
    ax.set_title("Idoneidad de los métodos de explotación", fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(handles=[Patch(color=C_MEJOR, label="Más recomendado"),
                       Patch(color=C_VIABLE, label="Viable"),
                       Patch(color=C_DESCARTADO, label="Descartado (-49)")],
              loc="lower right", frameon=False, fontsize=8)
    ax.margins(x=0.12)
    fig.tight_layout()
    return fig


def grafico_apilado(resultados: list[Puntaje]) -> Figure | None:
    """Aporte de cada componente al puntaje de los metodos viables."""
    viables = [p for p in resultados if not p.descartado]
    if not viables:
        return None
    fig, ax = plt.subplots(figsize=(9, 4.5))
    base = [0] * len(viables)
    nombres = [p.metodo for p in viables]
    for etiqueta, attr in (("Geometría", "geometria"), ("Mineral", "mineral"),
                           ("Techo", "techo"), ("Piso", "piso")):
        valores = [getattr(p, attr) for p in viables]
        ax.bar(nombres, valores, bottom=base, label=etiqueta, color=C_COMPONENTES[etiqueta])
        base = [b + v for b, v in zip(base, valores)]
    ax.set_ylabel("Puntaje")
    ax.set_title("Aporte por componente (métodos viables)", fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, ncol=4, fontsize=8, loc="upper right")
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    fig.tight_layout()
    return fig
