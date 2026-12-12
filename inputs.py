"""Widgets de entrada de Streamlit. Devuelve un Yacimiento listo para calcular."""
from __future__ import annotations

import streamlit as st

from core import classifiers as clf
from core.data import (DISCONTINUIDADES, DISTRIBUCION, ESPACIAMIENTO, FORMA, INCLINACION,
                       POTENCIA, RESISTENCIA)
from core.models import Geomecanica, Yacimiento


def _select(label: str, opciones: dict[str, str], key: str, index: int = 0) -> str:
    codigos = list(opciones)
    return st.selectbox(label, codigos, index=index, format_func=opciones.get, key=key)


def _potencia(numerico: bool) -> str:
    if not numerico:
        return _select("Potencia del mineral", POTENCIA, "potencia", 3)
    m = st.number_input("Potencia del mineral (m)", min_value=0.0, value=120.0, step=1.0)
    codigo = clf.clasificar_potencia(m)
    st.caption(f"Clasificación: **{POTENCIA[codigo]}**")
    return codigo


def _inclinacion(numerico: bool) -> str:
    if not numerico:
        return _select("Inclinación", INCLINACION, "inclinacion")
    g = st.number_input("Inclinación (°)", min_value=0.0, max_value=90.0, value=10.0, step=1.0)
    codigo = clf.clasificar_inclinacion(g)
    st.caption(f"Clasificación: **{INCLINACION[codigo]}**")
    return codigo


def _zona(nombre: str, clave: str, numerico: bool, defecto: tuple[int, int, int]) -> Geomecanica:
    st.markdown(f"**{nombre}**")
    if not numerico:
        return Geomecanica(
            _select("Resistencia de la roca", RESISTENCIA, f"{clave}_res", defecto[0]),
            _select("Espaciamiento entre fracturas", ESPACIAMIENTO, f"{clave}_esp", defecto[1]),
            _select("Resistencia de las discontinuidades", DISCONTINUIDADES, f"{clave}_dis",
                    defecto[2]))
    c1, c2 = st.columns(2)
    ucs = c1.number_input("Resistencia a compresión simple (MPa)", min_value=0.0,
                          value=60.0, key=f"{clave}_ucs")
    pres = c2.number_input("Presión del recubrimiento (MPa)", min_value=0.01,
                           value=4.0, key=f"{clave}_pres")
    res = clf.clasificar_resistencia(ucs, pres)
    base = st.radio("Espaciamiento según", ["Fracturas/m", "RQD (%)"], horizontal=True,
                    key=f"{clave}_base")
    if base == "Fracturas/m":
        esp = clf.clasificar_espaciamiento_fracturas(
            st.number_input("Fracturas por metro", min_value=0.0, value=5.0, key=f"{clave}_fm"))
    else:
        esp = clf.clasificar_espaciamiento_rqd(
            st.number_input("RQD (%)", min_value=0.0, max_value=100.0, value=60.0,
                            key=f"{clave}_rqd"))
    st.caption(f"Resistencia: **{RESISTENCIA[res]}** · Espaciamiento: **{ESPACIAMIENTO[esp]}**")
    dis = _select("Resistencia de las discontinuidades", DISCONTINUIDADES, f"{clave}_dis",
                  defecto[2])
    return Geomecanica(res, esp, dis)


def formulario() -> Yacimiento:
    """Renderiza el formulario en la barra lateral y devuelve las entradas."""
    with st.sidebar:
        st.header("Datos del yacimiento")
        numerico = st.toggle("Ingresar valores numéricos", value=False,
                             help="Clasifica automáticamente según los Cuadros 1.12 y 1.13.")
        st.subheader("Geometría y distribución de leyes")
        forma = _select("Forma", FORMA, "forma", 1)
        potencia = _potencia(numerico)
        inclinacion = _inclinacion(numerico)
        distribucion = _select("Distribución de leyes", DISTRIBUCION, "distribucion")
        prof = st.number_input("Profundidad desde la superficie (m) - informativa",
                               min_value=0.0, value=130.0, step=10.0)
        st.subheader("Geomecánica")
        mineral = _zona("Zona del mineral", "min", numerico, (1, 1, 1))
        techo = _zona("Caja techo", "tec", numerico, (2, 2, 1))
        piso = _zona("Caja piso", "pis", numerico, (1, 2, 0))
    return Yacimiento(forma, potencia, inclinacion, distribucion, mineral, techo, piso, prof)
