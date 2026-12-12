"""Clasificacion automatica de valores numericos (Cuadros 1.12 y 1.13)."""
from __future__ import annotations


def clasificar_potencia(metros: float) -> str:
    if metros < 10:
        return "E"
    if metros <= 30:
        return "IT"
    if metros <= 100:
        return "P"
    return "MP"


def clasificar_inclinacion(grados: float) -> str:
    if grados < 20:
        return "T"
    if grados <= 55:
        return "IT"
    return "IN"


def clasificar_resistencia(ucs_mpa: float, presion_recubrimiento_mpa: float) -> str:
    """Razon resistencia a compresion simple / presion del recubrimiento."""
    if presion_recubrimiento_mpa <= 0:
        raise ValueError("La presión del recubrimiento debe ser mayor que cero.")
    razon = ucs_mpa / presion_recubrimiento_mpa
    if razon < 8:
        return "P"
    return "M" if razon <= 15 else "A"


def clasificar_espaciamiento_fracturas(fracturas_por_metro: float) -> str:
    if fracturas_por_metro > 16:
        return "MP"
    if fracturas_por_metro >= 10:
        return "P"
    return "G" if fracturas_por_metro >= 3 else "MG"


def clasificar_espaciamiento_rqd(rqd: float) -> str:
    if rqd < 20:
        return "MP"
    if rqd < 40:
        return "P"
    return "G" if rqd < 70 else "MG"
