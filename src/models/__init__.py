"""Data models for compound interest calculator."""

from .frequency import CompoundFrequency
from .investment import InvestmentParameters
from .result import CalculationResult
from .history import CalculationHistory, HistoryEntry

__all__ = [
    'CompoundFrequency',
    'InvestmentParameters', 
    'CalculationResult',
    'CalculationHistory',
    'HistoryEntry'
]