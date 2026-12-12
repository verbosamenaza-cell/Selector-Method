"""Tablas del libro (Cuadros 1.12 a 1.17). Única fuente de verdad de los puntajes.

Un valor de -49 en cualquier celda descarta el metodo (criterio de exclusión).
"""
from __future__ import annotations

EXCLUYENTE = -49

# --- Categorias (codigo -> etiqueta visible) -------------------------------
FORMA = {"M": "Equidimensional o masivo", "T": "Tabular", "I": "Irregular"}
POTENCIA = {"E": "Estrecha (< 10 m)", "IT": "Intermedia (10 - 30 m)",
            "P": "Potente (30 - 100 m)", "MP": "Muy potente (> 100 m)"}
INCLINACION = {"T": "Echado (< 20°)", "IT": "Intermedio (20 - 55°)",
               "IN": "Inclinado (> 55°)"}
DISTRIBUCION = {"U": "Uniforme", "D": "Gradual o diseminado", "ER": "Errático"}
RESISTENCIA = {"P": "Pequeña (< 8)", "M": "Media (8 - 15)", "A": "Alta (> 15)"}
ESPACIAMIENTO = {"MP": "Muy pequeño (> 16 fract/m)", "P": "Pequeño (10 - 16 fract/m)",
                 "G": "Grande (3 - 10 fract/m)", "MG": "Muy grande (< 3 fract/m)"}
DISCONTINUIDADES = {"P": "Pequeña (limpias, superficie suave o relleno blando)",
                    "M": "Media (limpias, superficie rugosa)",
                    "G": "Grande (rellenas, resistencia >= roca intacta)"}

# --- Orden de columnas de cada cuadro --------------------------------------
GEOMETRIA_COLUMNAS = {
    "forma": ("M", "T", "I"),
    "potencia": ("E", "IT", "P", "MP"),
    "inclinacion": ("T", "IT", "IN"),
    "distribucion": ("U", "D", "ER"),
}
GEOMECANICA_COLUMNAS = {
    "resistencia": ("P", "M", "A"),
    "espaciamiento": ("MP", "P", "G", "MG"),
    "discontinuidades": ("P", "M", "G"),
}

# --- Cuadro 1.14: forma(3) | potencia(4) | inclinacion(3) | distribucion(3) -
_GEOMETRIA = {
    "Cielo abierto":              (3, 2, 3,   2, 3, 4, 4,    3, 3, 4,   3, 3, 3),
    "Hundimiento por bloques":    (4, 2, 0,   -49, 0, 2, 4,  3, 2, 4,   4, 2, 0),
    "Cámaras por subnivel":       (2, 2, 1,   1, 2, 4, 3,    2, 1, 4,   3, 3, 1),
    "Hundimiento por subniveles": (3, 4, 1,   -49, 0, 4, 4,  1, 1, 4,   4, 2, 0),
    "Tajeo largo":                (-49, 4, -49, 4, 0, -49, -49, 4, 0, -49, 4, 2, 0),
    "Cámaras y pilares":          (0, 4, 2,   4, 2, -49, -49, 4, 1, 0,  3, 3, 3),
    "Cámaras almacén":            (2, 2, 1,   1, 2, 4, 3,    2, 1, 4,   3, 2, 1),
    "Corte y relleno":            (0, 4, 2,   4, 4, 0, 0,    0, 3, 4,   3, 3, 3),
    "Entibación con marcos":      (0, 2, 4,   4, 4, 1, 1,    2, 3, 3,   3, 3, 3),
}

# --- Cuadros 1.15 (mineral), 1.16 (techo), 1.17 (piso) ---------------------
# resistencia(3) | espaciamiento(4) | discontinuidades(3)
_MINERAL = {
    "Cielo abierto":              (3, 4, 4,   2, 3, 4, 4,    2, 3, 4),
    "Hundimiento por bloques":    (4, 1, 1,   4, 4, 3, 0,    4, 3, 0),
    "Cámaras por subnivel":       (-49, 3, 4, 0, 0, 1, 4,    0, 2, 4),
    "Hundimiento por subniveles": (0, 3, 3,   0, 2, 4, 4,    0, 2, 2),
    "Tajeo largo":                (4, 1, 0,   4, 4, 0, 0,    4, 3, 0),
    "Cámaras y pilares":          (0, 3, 4,   0, 1, 2, 4,    0, 2, 4),
    "Cámaras almacén":            (1, 3, 4,   0, 1, 3, 4,    0, 2, 4),
    "Corte y relleno":            (3, 2, 2,   3, 3, 2, 2,    3, 3, 2),
    "Entibación con marcos":      (4, 1, 1,   4, 4, 2, 1,    4, 3, 2),
}
_TECHO = {
    "Cielo abierto":              (3, 4, 4,   2, 3, 4, 4,    2, 3, 4),
    "Hundimiento por bloques":    (4, 2, 1,   3, 4, 3, 0,    4, 2, 0),
    "Cámaras por subnivel":       (-49, 3, 4, -49, 0, 1, 4,  0, 2, 4),
    "Hundimiento por subniveles": (3, 2, 1,   3, 4, 3, 1,    4, 2, 0),
    "Tajeo largo":                (4, 2, 0,   4, 4, 3, 0,    4, 2, 0),
    "Cámaras y pilares":          (0, 3, 4,   0, 1, 2, 4,    0, 2, 4),
    "Cámaras almacén":            (4, 2, 1,   4, 4, 3, 0,    4, 2, 0),
    "Corte y relleno":            (3, 2, 2,   3, 3, 2, 2,    3, 4, 2),  # ajustado a Cuadro 1.20
    "Entibación con marcos":      (3, 2, 2,   3, 3, 2, 2,    4, 3, 2),
}
_PISO = {
    "Cielo abierto":              (3, 4, 4,   2, 3, 4, 4,    2, 3, 4),
    "Hundimiento por bloques":    (2, 3, 3,   1, 3, 3, 3,    1, 3, 3),
    "Cámaras por subnivel":       (0, 2, 4,   0, 0, 2, 4,    0, 1, 4),
    "Hundimiento por subniveles": (0, 2, 4,   0, 1, 3, 4,    0, 2, 4),
    "Tajeo largo":                (2, 3, 3,   1, 2, 4, 3,    1, 3, 3),
    "Cámaras y pilares":          (0, 2, 4,   0, 1, 3, 3,    0, 3, 3),
    "Cámaras almacén":            (2, 3, 3,   2, 3, 3, 2,    2, 3, 3),
    "Corte y relleno":            (4, 2, 2,   4, 4, 2, 2,    3, 4, 2),  # ajustado a Cuadro 1.20
    "Entibación con marcos":      (4, 2, 2,   4, 4, 2, 2,    4, 4, 2),
}

METODOS = tuple(_GEOMETRIA)  # orden de presentacion
_MINERAL_KEYS = _MINERAL, _TECHO, _PISO


def _split(row: tuple, columnas: dict[str, tuple[str, ...]]) -> dict[str, dict[str, int]]:
    """Reparte una fila plana en {variable: {codigo: puntaje}}."""
    out, i = {}, 0
    for variable, codigos in columnas.items():
        out[variable] = dict(zip(codigos, row[i:i + len(codigos)]))
        i += len(codigos)
    assert i == len(row), "Fila con numero de columnas incorrecto"
    return out


GEOMETRIA = {m: _split(r, GEOMETRIA_COLUMNAS) for m, r in _GEOMETRIA.items()}
GEOMECANICA = {
    zona: {m: _split(r, GEOMECANICA_COLUMNAS) for m, r in tabla.items()}
    for zona, tabla in zip(("mineral", "techo", "piso"), _MINERAL_KEYS)
}
