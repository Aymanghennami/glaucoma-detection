"""
Modèles CNN pour la détection du glaucome
"""

from .fundus_cnn import FundusCNN
from .oct_cnn import OCTCNN
from .fusion_model import FusionModel

__all__ = [
    'FundusCNN',
    'OCTCNN',
    'FusionModel'
]
