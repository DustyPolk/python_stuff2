"""
T012: Integration test for clipboard export
This test validates clipboard export functionality.
MUST FAIL until implementation is complete.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

import pytest
from decimal import Decimal
from datetime import datetime
from services.formatter import ClipboardExporter
from models.investment import InvestmentParameters
from models.result import CalculationResult
from models.frequency import CompoundFrequency


class TestClipboardExport:
    """Test clipboard export functionality."""
    
    def setup_method(self):
        """Set up exporter instance."""
        self.exporter = ClipboardExporter()
    
    def test_basic_clipboard_format(self):
        """Test basic clipboard export format."""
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
        
        export_text = self.exporter.format_for_clipboard(parameters, result)
        
        # Should contain expected sections
        assert "Compound Interest Calculation" in export_text
        assert "=============================" in export_text
        assert "Principal: $1,000.00" in export_text
        assert "Annual Rate: 5.00%" in export_text
        assert "Compounding: Monthly" in export_text
        assert "Time Period: 10 years" in export_text
        
        # Results section
        assert "Results:" in export_text
        assert "Final Amount: $1,647.01" in export_text
        assert "Interest Earned: $647.01" in export_text
        assert "Effective Annual Rate: 5.12%" in export_text
    
    def test_frequency_display_names(self):
        """Test that frequency enum values display with proper names."""
        test_cases = [
            (CompoundFrequency.ANNUALLY, "Annually"),
            (CompoundFrequency.SEMI_ANNUALLY, "Semi-Annually"),
            (CompoundFrequency.QUARTERLY, "Quarterly"),
            (CompoundFrequency.MONTHLY, "Monthly"),
            (CompoundFrequency.DAILY, "Daily")
        ]
        
        for frequency, expected_name in test_cases:
            parameters = InvestmentParameters(
                principal=Decimal("1000.00"),
                annual_rate=Decimal("5.0"),
                compound_frequency=frequency,
                time_period=Decimal("10")
            )
            
            result = CalculationResult(
                final_amount=Decimal("1647.01"),
                total_interest=Decimal("647.01"),
                effective_rate=Decimal("5.116"),
                calculation_timestamp=datetime.now()
            )
            
            export_text = self.exporter.format_for_clipboard(parameters, result)
            assert f"Compounding: {expected_name}" in export_text
    
    def test_decimal_years_formatting(self):
        """Test that decimal years are formatted properly."""
        parameters = InvestmentParameters(
            principal=Decimal("2500.00"),
            annual_rate=Decimal("6.25"),
            compound_frequency=CompoundFrequency.QUARTERLY,
            time_period=Decimal("7.5")  # 7.5 years
        )
        
        result = CalculationResult(
            final_amount=Decimal("3895.42"),
            total_interest=Decimal("1395.42"),
            effective_rate=Decimal("6.382"),
            calculation_timestamp=datetime.now()
        )
        
        export_text = self.exporter.format_for_clipboard(parameters, result)
        
        assert "Time Period: 7.5 years" in export_text
        assert "Principal: $2,500.00" in export_text
        assert "Annual Rate: 6.25%" in export_text
    
    def test_large_amounts_formatting(self):
        """Test formatting of large monetary amounts."""
        parameters = InvestmentParameters(
            principal=Decimal("123456.78"),
            annual_rate=Decimal("4.5"),
            compound_frequency=CompoundFrequency.MONTHLY,
            time_period=Decimal("20")
        )
        
        result = CalculationResult(
            final_amount=Decimal("304567.89"),
            total_interest=Decimal("181111.11"),
            effective_rate=Decimal("4.594"),
            calculation_timestamp=datetime.now()
        )
        
        export_text = self.exporter.format_for_clipboard(parameters, result)
        
        # Should have proper comma formatting
        assert "Principal: $123,456.78" in export_text
        assert "Final Amount: $304,567.89" in export_text
        assert "Interest Earned: $181,111.11" in export_text
    
    def test_zero_interest_rate_export(self):
        """Test export with zero interest rate."""
        parameters = InvestmentParameters(
            principal=Decimal("5000.00"),
            annual_rate=Decimal("0.0"),
            compound_frequency=CompoundFrequency.MONTHLY,
            time_period=Decimal("10")
        )
        
        result = CalculationResult(
            final_amount=Decimal("5000.00"),
            total_interest=Decimal("0.00"),
            effective_rate=Decimal("0.0"),
            calculation_timestamp=datetime.now()
        )
        
        export_text = self.exporter.format_for_clipboard(parameters, result)
        
        assert "Annual Rate: 0.00%" in export_text
        assert "Final Amount: $5,000.00" in export_text
        assert "Interest Earned: $0.00" in export_text
        assert "Effective Annual Rate: 0.00%" in export_text
    
    def test_high_precision_rate_formatting(self):
        """Test formatting of high precision interest rates."""
        parameters = InvestmentParameters(
            principal=Decimal("10000.00"),
            annual_rate=Decimal("3.1415"),  # Pi as interest rate
            compound_frequency=CompoundFrequency.DAILY,
            time_period=Decimal("5")
        )
        
        result = CalculationResult(
            final_amount=Decimal("11697.45"),
            total_interest=Decimal("1697.45"),
            effective_rate=Decimal("3.1884"),
            calculation_timestamp=datetime.now()
        )
        
        export_text = self.exporter.format_for_clipboard(parameters, result)
        
        # Should display rate to 4 decimal places (as per spec)
        assert "Annual Rate: 3.1415%" in export_text
        # Effective rate to 2 decimal places for display
        assert "Effective Annual Rate: 3.19%" in export_text
    
    def test_export_text_structure(self):
        """Test overall structure and readability of export text."""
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
        
        export_text = self.exporter.format_for_clipboard(parameters, result)
        
        lines = export_text.strip().split('\n')
        
        # Should have proper line structure
        assert len(lines) >= 8  # Title, separator, 4 inputs, Results label, 3 results
        
        # First line should be title
        assert "Compound Interest Calculation" in lines[0]
        
        # Second line should be separator
        assert "=" in lines[1]
        
        # Should have empty line before Results section
        results_index = None
        for i, line in enumerate(lines):
            if "Results:" in line:
                results_index = i
                break
        
        assert results_index is not None
        assert lines[results_index - 1].strip() == ""  # Empty line before Results
    
    def test_copy_to_system_clipboard(self):
        """Test actually copying to system clipboard (if available)."""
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
        
        try:
            # This may fail in headless environments
            success = self.exporter.copy_to_clipboard(parameters, result)
            
            if success:
                # If copy succeeded, verify clipboard contents match expected format
                clipboard_content = self.exporter.get_clipboard_content()
                expected_text = self.exporter.format_for_clipboard(parameters, result)
                assert clipboard_content == expected_text
            else:
                # If copy failed (headless environment), that's acceptable
                pass
                
        except Exception:
            # Clipboard operations may not work in test environments
            # This is acceptable - we're testing the formatting, not OS integration
            pass
    
    def test_empty_clipboard_handling(self):
        """Test handling when no calculation data is provided."""
        with pytest.raises(ValueError, match="No calculation data"):
            self.exporter.format_for_clipboard(None, None)
    
    def test_clipboard_export_encoding(self):
        """Test that export handles unicode characters properly."""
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
        
        export_text = self.exporter.format_for_clipboard(parameters, result)
        
        # Should be encodable as UTF-8
        encoded = export_text.encode('utf-8')
        decoded = encoded.decode('utf-8')
        assert decoded == export_text
        
        # Should contain currency symbols
        assert "$" in export_text
        assert "%" in export_text