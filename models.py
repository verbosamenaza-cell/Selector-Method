"""Modelos de datos (entradas y resultados) del metodo de seleccion."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Geomecanica:
    """Clasificacion geomecanica de una zona (mineral, techo o piso)."""
    resistencia: str        # P | M | A
    espaciamiento: str      # MP | P | G | MG
    discontinuidades: str   # P | M | G


@dataclass(frozen=True)
class Yacimiento:
    """Entradas completas del metodo."""
    forma: str              # M | T | I
    potencia: str           # E | IT | P | MP
    inclinacion: str        # T | IT | IN
    distribucion: str       # U | D | ER
    mineral: Geomecanica
    techo: Geomecanica
    piso: Geomecanica
    profundidad_m: float | None = None  # informativo, no puntua


@dataclass(frozen=True)
class Puntaje:
    """Puntaje desglosado de un metodo de explotacion."""
    metodo: str
    geometria: int
    mineral: int
    techo: int
    piso: int
    descartado: bool

    @property
    def total(self) -> int:
        return self.geometria + self.mineral + self.techo + self.piso
