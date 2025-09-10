"""
T017: Create CalculationHistory and HistoryEntry models
Defines the session-based history of calculations.
"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
from .investment import InvestmentParameters
from .result import CalculationResult


@dataclass
class HistoryEntry:
    """Single calculation record in history."""
    
    parameters: InvestmentParameters
    result: CalculationResult
    entry_id: int
    
    def __post_init__(self):
        """Validate entry after initialization."""
        if self.entry_id <= 0:
            raise ValueError("Entry ID must be positive")
        if not isinstance(self.parameters, InvestmentParameters):
            raise TypeError("Parameters must be InvestmentParameters instance")
        if not isinstance(self.result, CalculationResult):
            raise TypeError("Result must be CalculationResult instance")
    
    def to_summary_string(self) -> str:
        """Create a summary string for display in history."""
        return (
            f"${self.parameters.principal:,.2f} at {self.parameters.annual_rate}% "
            f"({self.parameters.compound_frequency.to_display_string()}) "
            f"for {self.parameters.time_period} years → "
            f"${self.result.final_amount:,.2f}"
        )


@dataclass
class CalculationHistory:
    """Session-based history of calculations with maximum 5 entries."""
    
    entries: List[HistoryEntry] = field(default_factory=list)
    session_start: datetime = field(default_factory=datetime.now)
    max_entries: int = field(default=5, init=False)
    _next_entry_id: int = field(default=1, init=False)
    
    def add_entry(self, entry: HistoryEntry) -> None:
        """Add entry to history, maintaining maximum of 5 items (FIFO)."""
        # Assign next ID if not already set
        if entry.entry_id == 0:
            entry.entry_id = self._next_entry_id
        
        # Update next ID counter
        self._next_entry_id = max(self._next_entry_id, entry.entry_id) + 1
        
        # Add entry
        self.entries.append(entry)
        
        # Maintain maximum size (FIFO - remove oldest)
        if len(self.entries) > self.max_entries:
            self.entries.pop(0)
    
    def add_calculation(
        self, 
        parameters: InvestmentParameters, 
        result: CalculationResult
    ) -> HistoryEntry:
        """Add a new calculation to history and return the created entry."""
        entry = HistoryEntry(
            parameters=parameters,
            result=result,
            entry_id=self._next_entry_id
        )
        
        self.add_entry(entry)
        return entry
    
    def get_latest(self) -> Optional[HistoryEntry]:
        """Get the most recent calculation entry."""
        return self.entries[-1] if self.entries else None
    
    def get_entry_by_id(self, entry_id: int) -> Optional[HistoryEntry]:
        """Get entry by its ID."""
        for entry in self.entries:
            if entry.entry_id == entry_id:
                return entry
        return None
    
    def clear(self) -> None:
        """Clear all history entries."""
        self.entries.clear()
        self._next_entry_id = 1
    
    def get_entries_reversed(self) -> List[HistoryEntry]:
        """Get entries in reverse chronological order (newest first)."""
        return list(reversed(self.entries))
    
    def is_empty(self) -> bool:
        """Check if history is empty."""
        return len(self.entries) == 0
    
    def is_full(self) -> bool:
        """Check if history has reached maximum capacity."""
        return len(self.entries) >= self.max_entries
    
    def get_summary_lines(self) -> List[str]:
        """Get history as list of summary strings for display."""
        if not self.entries:
            return ["No calculations in history"]
        
        lines = []
        for entry in self.get_entries_reversed():
            lines.append(f"{entry.entry_id}. {entry.to_summary_string()}")
        
        return lines
    
    def to_dict(self) -> dict:
        """Convert history to dictionary for serialization."""
        return {
            'session_start': self.session_start.isoformat(),
            'entry_count': len(self.entries),
            'entries': [
                {
                    'id': entry.entry_id,
                    'parameters': entry.parameters.to_dict(),
                    'result': entry.result.to_dict(),
                    'timestamp': entry.result.calculation_timestamp.isoformat()
                }
                for entry in self.entries
            ]
        }