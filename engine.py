"""Motor de calculo: puntua y ordena los metodos de explotacion."""
from __future__ import annotations

from .data import EXCLUYENTE, GEOMECANICA, GEOMETRIA, METODOS
from .models import Geomecanica, Puntaje, Yacimiento

_GEOM_VARS = ("forma", "potencia", "inclinacion", "distribucion")
_ZONAS = ("mineral", "techo", "piso")


def _puntaje_geometria(metodo: str, y: Yacimiento) -> tuple[int, bool]:
    celdas = [GEOMETRIA[metodo][v][getattr(y, v)] for v in _GEOM_VARS]
    return sum(celdas), EXCLUYENTE in celdas


def _puntaje_zona(metodo: str, zona: str, g: Geomecanica) -> tuple[int, bool]:
    tabla = GEOMECANICA[zona][metodo]
    celdas = [tabla["resistencia"][g.resistencia],
              tabla["espaciamiento"][g.espaciamiento],
              tabla["discontinuidades"][g.discontinuidades]]
    return sum(celdas), EXCLUYENTE in celdas


def calcular(y: Yacimiento) -> list[Puntaje]:
    """Devuelve los puntajes de todos los metodos, ordenados de mejor a peor.

    Los metodos descartados (alguna celda = -49) quedan al final.
    """
    resultados = []
    for metodo in METODOS:
        geo, excl = _puntaje_geometria(metodo, y)
        zonas = {}
        for zona in _ZONAS:
            zonas[zona], e = _puntaje_zona(metodo, zona, getattr(y, zona))
            excl = excl or e
        resultados.append(Puntaje(metodo, geo, zonas["mineral"], zonas["techo"],
                                  zonas["piso"], excl))
    return sorted(resultados, key=lambda p: (p.descartado, -p.total))


def relativo_al_mejor(resultados: list[Puntaje]) -> dict[str, float | None]:
    """Puntaje como % del mejor metodo viable (None si esta descartado)."""
    viables = [p.total for p in resultados if not p.descartado]
    mejor = max(viables, default=0)
    return {p.metodo: (round(100 * p.total / mejor, 1) if not p.descartado and mejor > 0 else None)
            for p in resultados}
