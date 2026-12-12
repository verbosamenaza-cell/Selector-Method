"""Selección del método de explotación minera - punto de entrada de Streamlit.

Ejecutar:  streamlit run app.py
"""
from __future__ import annotations

import pandas as pd
import streamlit as st

from core.engine import calcular, relativo_al_mejor
from ui.charts import grafico_apilado, grafico_totales
from ui.inputs import formulario
from ui.report import generar_pdf

st.set_page_config(page_title="Selección de método de explotación", page_icon="⛏️", layout="wide")
st.title("⛏️ Selección del método de explotación")
st.caption("Puntaje total = Geometría y leyes + Mineral + Techo + Piso. "
           "Un valor de -49 en cualquier cuadro descarta el método.")

yacimiento = formulario()
resultados = calcular(yacimiento)
mejor = next((p for p in resultados if not p.descartado), None)

if mejor:
    st.success(f"Método más recomendado: **{mejor.metodo}** ({mejor.total} puntos)")
else:
    st.error("Todos los métodos fueron descartados con las características ingresadas.")

st.pyplot(grafico_totales(resultados), width="stretch")

fig_apilado = grafico_apilado(resultados)
if fig_apilado is not None:
    with st.expander("Ver aporte por componente"):
        st.pyplot(fig_apilado, width="stretch")

rel = relativo_al_mejor(resultados)
tabla = pd.DataFrame([{
    "Método": p.metodo, "Geometría": p.geometria, "Mineral": p.mineral, "Techo": p.techo,
    "Piso": p.piso, "Total": p.total,
    "% del mejor": rel[p.metodo], "Estado": "Descartado" if p.descartado else "Viable",
} for p in resultados])
tabla.index = range(1, len(tabla) + 1)
st.subheader("Ranking")
st.dataframe(tabla, width="stretch")

st.download_button("📄 Exportar informe en PDF", data=generar_pdf(yacimiento, resultados),
                   file_name="seleccion_metodo_explotacion.pdf", mime="application/pdf")
st.caption("El método entrega puntajes de idoneidad, no probabilidades.")
