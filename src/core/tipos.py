"""Datos inmutables del dominio AquaWatch (núcleo funcional).

Aquí no hay lógica ni efectos secundarios: solo estructuras congeladas.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Generic, Optional, TypeVar, Union

T = TypeVar("T")
E = TypeVar("E")

# --- Option: ausencia de valor ---------------------------------------------
Option = Optional  # Option[float] equivale a float | None


# --- Result: éxito o error explícito ----------------------------------------
@dataclass(frozen=True)
class Ok(Generic[T]):
    valor: T


@dataclass(frozen=True)
class Err(Generic[E]):
    error: E


Result = Union[Ok[T], Err[E]]


# --- Dominio -----------------------------------------------------------------
class Nivel(Enum):
    NORMAL = "NORMAL"
    ADVERTENCIA = "ADVERTENCIA"
    CRITICO = "CRITICO"


@dataclass(frozen=True)
class Lectura:
    timestamp: datetime
    sensor_id: str
    piscina: str
    temperatura: Option[float]
    salinidad: Option[float]
    ph: Option[float]
    oxigeno: Option[float]


@dataclass(frozen=True)
class Umbral:
    variable: str
    normal_min: float
    normal_max: float
    critico_min: float
    critico_max: float


@dataclass(frozen=True)
class Alerta:
    piscina: str
    timestamp: datetime
    variable: str
    valor: float
    nivel: Nivel


@dataclass(frozen=True)
class ResumenPiscina:
    piscina: str
    total: int
    validas: int
    invalidas: int
    promedios: tuple[tuple[str, float], ...]
    alertas_por_nivel: tuple[tuple[Nivel, int], ...]


# --- Errores tipados ---------------------------------------------------------
@dataclass(frozen=True)
class ErrorFormato:
    linea: int
    detalle: str  # columnas faltantes o sobrantes


@dataclass(frozen=True)
class ErrorParseo:
    linea: int
    campo: str
    texto: str  # p. ej. "abc"


@dataclass(frozen=True)
class ErrorFisico:
    linea: int
    campo: str
    valor: float  # p. ej. oxigeno = -1.0


Error = Union[ErrorFormato, ErrorParseo, ErrorFisico]
