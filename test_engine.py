"""Verifica el motor contra el ejemplo resuelto del libro (Cuadros 1.19 y 1.20)."""
from core.engine import calcular
from core.models import Geomecanica, Yacimiento

# Cuadro 1.19: tabular, muy potente, tumbado, uniforme.
EJEMPLO = Yacimiento(
    forma="T", potencia="MP", inclinacion="T", distribucion="U",
    mineral=Geomecanica("M", "P", "M"),
    techo=Geomecanica("A", "G", "M"),
    piso=Geomecanica("M", "G", "P"),
)

# Cuadro 1.20: (geometria, mineral, techo, piso, total)
ESPERADO = {
    "Cielo abierto": (12, 10, 11, 10, 43),
    "Hundimiento por bloques": (13, 8, 6, 7, 34),
    "Cámaras por subnivel": (10, 5, 7, 4, 26),
    "Hundimiento por subniveles": (13, 7, 6, 5, 31),
    "Tajeo largo": (-37, 8, 5, 8, -16),
    "Cámaras y pilares": (-38, 6, 8, 5, -19),
    "Cámaras almacén": (10, 6, 6, 8, 30),
    "Corte y relleno": (7, 8, 8, 7, 30),
    "Entibación con marcos": (8, 8, 7, 8, 31),
}


def test_ejemplo_libro():
    obtenido = {p.metodo: (p.geometria, p.mineral, p.techo, p.piso, p.total)
                for p in calcular(EJEMPLO)}
    assert obtenido == ESPERADO


def test_orden_y_descartes():
    res = calcular(EJEMPLO)
    assert res[0].metodo == "Cielo abierto"
    assert {p.metodo for p in res if p.descartado} == {"Tajeo largo", "Cámaras y pilares"}
    assert all(p.descartado for p in res[-2:])
