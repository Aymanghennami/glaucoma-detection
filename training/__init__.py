"""
Module d'entraînement des modèles
"""

from .train_fundus import train_fundus_model
from .train_oct import train_oct_model
from .train_fusion import train_fusion_model

__all__ = [
    'train_fundus_model',
    'train_oct_model',
    'train_fusion_model'
]
