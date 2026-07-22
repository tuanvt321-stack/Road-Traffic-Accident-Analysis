"""Road traffic accident analysis package."""

from .data import load_collision_data, prepare_collision_data
from .modeling import train_and_evaluate_models
from .statistics import chi_square_association, severity_summary

__all__ = [
    "load_collision_data",
    "prepare_collision_data",
    "train_and_evaluate_models",
    "chi_square_association",
    "severity_summary",
]

__version__ = "1.0.0"
