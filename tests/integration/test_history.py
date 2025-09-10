"""
T011: Integration test for history feature (5 items max)
This test validates the calculation history functionality.
MUST FAIL until implementation is complete.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

import pytest
from decimal import Decimal
from datetime import datetime
from models.history import CalculationHistory, HistoryEntry
from models.investment import InvestmentParameters
from models.result import CalculationResult
from models.frequency import CompoundFrequency


class TestHistoryFeature:
    """Test calculation history management."""
    
    def setup_method(self):
        """Set up fresh history instance for each test."""
        self.history = CalculationHistory()
    
    def test_history_initialization(self):
        """Test that history initializes empty."""
        assert len(self.history.entries) == 0
        assert isinstance(self.history.session_start, datetime)
    
    def test_add_single_calculation(self):
        """Test adding a single calculation to history."""
        parameters = InvestmentParameters(
            principal=Decimal("1000.00"),
            annual_rate=Decimal("5.0"),
            compound_frequency=CompoundFrequency.MONTHLY,
            time_period=Decimal("10")
        )
        
        result = CalculationResult(
            final_amount=Decimal("1647.01"),
            total_interest=Decimal("647.01"),
            effective_rate=Decimal("5.116"),
            calculation_timestamp=datetime.now()
        )
        
        entry = HistoryEntry(
            parameters=parameters,
            result=result,
            entry_id=1
        )
        
        self.history.add_entry(entry)
        
        assert len(self.history.entries) == 1
        assert self.history.entries[0] == entry
        assert self.history.entries[0].entry_id == 1
    
    def test_add_multiple_calculations(self):
        """Test adding multiple calculations maintains order."""
        entries = []
        
        for i in range(3):
            parameters = InvestmentParameters(
                principal=Decimal(str(1000 * (i + 1))),
                annual_rate=Decimal("5.0"),
                compound_frequency=CompoundFrequency.MONTHLY,
                time_period=Decimal("10")
            )
            
            result = CalculationResult(
                final_amount=Decimal(str(1647 * (i + 1))),
                total_interest=Decimal(str(647 * (i + 1))),
                effective_rate=Decimal("5.116"),
                calculation_timestamp=datetime.now()
            )
            
            entry = HistoryEntry(
                parameters=parameters,
                result=result,
                entry_id=i + 1
            )
            
            entries.append(entry)
            self.history.add_entry(entry)
        
        assert len(self.history.entries) == 3
        
        # Should maintain chronological order
        for i, entry in enumerate(self.history.entries):
            assert entry.entry_id == i + 1
            assert entry.parameters.principal == Decimal(str(1000 * (i + 1)))
    
    def test_history_max_five_items(self):
        """Test that history maintains maximum of 5 items."""
        # Add 7 calculations
        for i in range(7):
            parameters = InvestmentParameters(
                principal=Decimal(str(1000 + i * 100)),
                annual_rate=Decimal("5.0"),
                compound_frequency=CompoundFrequency.MONTHLY,
                time_period=Decimal("10")
            )
            
            result = CalculationResult(
                final_amount=Decimal(str(1647 + i * 100)),
                total_interest=Decimal(str(647 + i * 100)),
                effective_rate=Decimal("5.116"),
                calculation_timestamp=datetime.now()
            )
            
            entry = HistoryEntry(
                parameters=parameters,
                result=result,
                entry_id=i + 1
            )
            
            self.history.add_entry(entry)
        
        # Should only keep latest 5
        assert len(self.history.entries) == 5
        
        # Should have entries 3, 4, 5, 6, 7 (latest 5)
        expected_ids = [3, 4, 5, 6, 7]
        actual_ids = [entry.entry_id for entry in self.history.entries]
        assert actual_ids == expected_ids
        
        # First entry should be the oldest remaining (entry_id=3)
        assert self.history.entries[0].entry_id == 3
        assert self.history.entries[0].parameters.principal == Decimal("1200.00")  # 1000 + 2*100
        
        # Last entry should be the newest (entry_id=7)
        assert self.history.entries[-1].entry_id == 7
        assert self.history.entries[-1].parameters.principal == Decimal("1600.00")  # 1000 + 6*100
    
    def test_history_fifo_behavior(self):
        """Test that old entries are removed FIFO when exceeding 5 items."""
        # Add exactly 5 entries
        for i in range(5):
            entry = HistoryEntry(
                parameters=InvestmentParameters(
                    principal=Decimal(str(1000 + i)),
                    annual_rate=Decimal("5.0"),
                    compound_frequency=CompoundFrequency.MONTHLY,
                    time_period=Decimal("10")
                ),
                result=CalculationResult(
                    final_amount=Decimal(str(1647 + i)),
                    total_interest=Decimal(str(647 + i)),
                    effective_rate=Decimal("5.116"),
                    calculation_timestamp=datetime.now()
                ),
                entry_id=i + 1
            )
            self.history.add_entry(entry)
        
        # All 5 entries should be present
        assert len(self.history.entries) == 5
        assert self.history.entries[0].entry_id == 1  # Oldest
        assert self.history.entries[-1].entry_id == 5  # Newest
        
        # Add 6th entry
        sixth_entry = HistoryEntry(
            parameters=InvestmentParameters(
                principal=Decimal("2000.00"),
                annual_rate=Decimal("7.0"),
                compound_frequency=CompoundFrequency.QUARTERLY,
                time_period=Decimal("5")
            ),
            result=CalculationResult(
                final_amount=Decimal("2500.00"),
                total_interest=Decimal("500.00"),
                effective_rate=Decimal("7.012"),
                calculation_timestamp=datetime.now()
            ),
            entry_id=6
        )
        self.history.add_entry(sixth_entry)
        
        # Should still have 5 entries
        assert len(self.history.entries) == 5
        
        # First entry (id=1) should be removed, now starts with id=2
        assert self.history.entries[0].entry_id == 2
        assert self.history.entries[-1].entry_id == 6  # Newest
        
        # Verify the removed entry is not present
        entry_ids = [entry.entry_id for entry in self.history.entries]
        assert 1 not in entry_ids
        assert entry_ids == [2, 3, 4, 5, 6]
    
    def test_history_get_latest_entry(self):
        """Test getting the most recent calculation."""
        # Add some entries
        for i in range(3):
            entry = HistoryEntry(
                parameters=InvestmentParameters(
                    principal=Decimal(str(1000 + i * 500)),
                    annual_rate=Decimal("5.0"),
                    compound_frequency=CompoundFrequency.MONTHLY,
                    time_period=Decimal("10")
                ),
                result=CalculationResult(
                    final_amount=Decimal(str(1647 + i * 500)),
                    total_interest=Decimal(str(647 + i * 500)),
                    effective_rate=Decimal("5.116"),
                    calculation_timestamp=datetime.now()
                ),
                entry_id=i + 1
            )
            self.history.add_entry(entry)
        
        latest = self.history.get_latest()
        
        assert latest is not None
        assert latest.entry_id == 3  # Last added
        assert latest.parameters.principal == Decimal("2000.00")  # 1000 + 2*500
    
    def test_history_empty_get_latest(self):
        """Test getting latest from empty history returns None."""
        latest = self.history.get_latest()
        assert latest is None
    
    def test_history_clear(self):
        """Test clearing history removes all entries.""" 
        # Add some entries
        for i in range(3):
            entry = HistoryEntry(
                parameters=InvestmentParameters(
                    principal=Decimal("1000.00"),
                    annual_rate=Decimal("5.0"),
                    compound_frequency=CompoundFrequency.MONTHLY,
                    time_period=Decimal("10")
                ),
                result=CalculationResult(
                    final_amount=Decimal("1647.01"),
                    total_interest=Decimal("647.01"),
                    effective_rate=Decimal("5.116"),
                    calculation_timestamp=datetime.now()
                ),
                entry_id=i + 1
            )
            self.history.add_entry(entry)
        
        assert len(self.history.entries) == 3
        
        self.history.clear()
        
        assert len(self.history.entries) == 0
    
    def test_history_session_persistence(self):
        """Test that session_start remains constant during session."""
        start_time = self.history.session_start
        
        # Add entries
        for i in range(2):
            entry = HistoryEntry(
                parameters=InvestmentParameters(
                    principal=Decimal("1000.00"),
                    annual_rate=Decimal("5.0"),
                    compound_frequency=CompoundFrequency.MONTHLY,
                    time_period=Decimal("10")
                ),
                result=CalculationResult(
                    final_amount=Decimal("1647.01"),
                    total_interest=Decimal("647.01"),
                    effective_rate=Decimal("5.116"),
                    calculation_timestamp=datetime.now()
                ),
                entry_id=i + 1
            )
            self.history.add_entry(entry)
        
        # Session start should remain the same
        assert self.history.session_start == start_time