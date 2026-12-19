"""Umbrales de calidad del agua para L. vannamei (valores de referencia).

MappingProxyType hace que el diccionario sea de solo lectura.
"""
from types import MappingProxyType

from src.core.tipos import Umbral

CONFIG_UMBRALES = MappingProxyType({
    "temperatura": Umbral("temperatura", 26.0, 32.0, 24.0, 33.0),
    "salinidad": Umbral("salinidad", 15.0, 25.0, 5.0, 40.0),
    "ph": Umbral("ph", 7.0, 8.5, 6.5, 9.0),
    "oxigeno": Umbral("oxigeno", 4.0, float("inf"), 3.0, float("inf")),
})
