"""Entidades del sistema: Grupo, Mesa, Mozo, Cocinero, Pedido."""

from .grupo import Grupo
from .mesa import Mesa
from .mozo import Mozo
from .cocinero import Cocinero
from .pedido import Pedido

__all__ = [
    "Grupo",
    "Mesa",
    "Mozo",
    "Cocinero",
    "Pedido",
]