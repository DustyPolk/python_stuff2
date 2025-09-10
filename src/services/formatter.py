"""
T021: Create formatted output generator
Service for formatting calculation results for various output types.
"""
import tkinter as tk
from decimal import Decimal
from typing import Optional
from models.investment import InvestmentParameters
from models.result import CalculationResult


class OutputFormatter:
    """Base formatter for calculation results."""
    
    def format_currency(self, amount: Decimal, include_symbol: bool = True) -> str:
        """Format decimal amount as currency string."""
        formatted = f"{amount:,.2f}"
        return f"${formatted}" if include_symbol else formatted
    
    def format_percentage(self, rate: Decimal, decimal_places: int = 2) -> str:
        """Format decimal rate as percentage string."""
        rounded = rate.quantize(Decimal('0.01') if decimal_places == 2 else Decimal('0.001'))
        # Remove trailing zeros after decimal point
        formatted = f"{rounded:.{decimal_places}f}".rstrip('0').rstrip('.')
        return f"{formatted}%"


class HumanReadableFormatter(OutputFormatter):
    """Formatter for human-readable console output."""
    
    def format_calculation_result(
        self, 
        parameters: InvestmentParameters,
        result: CalculationResult
    ) -> str:
        """Format complete calculation result for human reading."""
        lines = [
            "Compound Interest Calculation Results",
            "=====================================",
            f"Principal Amount: {self.format_currency(parameters.principal)}",
            f"Annual Rate: {self.format_percentage(parameters.annual_rate)}",
            f"Compounding: {parameters.compound_frequency.to_display_string()}",
            f"Time Period: {parameters.time_period} years",
            "",
            f"Final Amount: {self.format_currency(result.final_amount)}",
            f"Interest Earned: {self.format_currency(result.total_interest)}",
            f"Effective Annual Rate: {self.format_percentage(result.effective_rate)}"
        ]
        
        return "\n".join(lines)


class JsonFormatter(OutputFormatter):
    """Formatter for JSON output."""
    
    def format_calculation_result(
        self,
        parameters: InvestmentParameters, 
        result: CalculationResult
    ) -> dict:
        """Format calculation result as JSON-serializable dictionary."""
        return {
            'final_amount': float(result.final_amount),
            'interest_earned': float(result.total_interest),
            'effective_rate': float(result.effective_rate),
            'parameters': {
                'principal': float(parameters.principal),
                'rate': float(parameters.annual_rate),
                'frequency': parameters.compound_frequency.to_cli_string(),
                'years': float(parameters.time_period)
            }
        }


class CsvFormatter(OutputFormatter):
    """Formatter for CSV output."""
    
    def get_header(self) -> str:
        """Get CSV header row."""
        return "principal,rate,frequency,years,final_amount,interest_earned,effective_rate"
    
    def format_calculation_result(
        self,
        parameters: InvestmentParameters,
        result: CalculationResult
    ) -> str:
        """Format calculation result as CSV row."""
        values = [
            str(parameters.principal),
            str(parameters.annual_rate),
            parameters.compound_frequency.to_cli_string(),
            str(parameters.time_period),
            str(result.final_amount),
            str(result.total_interest),
            str(result.effective_rate)
        ]
        
        return ",".join(values)
    
    def format_with_header(
        self,
        parameters: InvestmentParameters,
        result: CalculationResult
    ) -> str:
        """Format calculation result with CSV header."""
        return f"{self.get_header()}\n{self.format_calculation_result(parameters, result)}"


class ClipboardExporter(OutputFormatter):
    """Service for exporting calculation results to clipboard."""
    
    def format_for_clipboard(
        self,
        parameters: InvestmentParameters,
        result: CalculationResult
    ) -> str:
        """Format calculation result for clipboard export."""
        if parameters is None or result is None:
            raise ValueError("No calculation data to export")
        
        lines = [
            "Compound Interest Calculation",
            "=============================",
            f"Principal: {self.format_currency(parameters.principal)}",
            f"Annual Rate: {self.format_percentage(parameters.annual_rate)}",
            f"Compounding: {parameters.compound_frequency.to_display_string()}",
            f"Time Period: {parameters.time_period} years",
            "",
            "Results:",
            f"Final Amount: {self.format_currency(result.final_amount)}",
            f"Interest Earned: {self.format_currency(result.total_interest)}",
            f"Effective Annual Rate: {self.format_percentage(result.effective_rate)}"
        ]
        
        return "\n".join(lines)
    
    def copy_to_clipboard(
        self,
        parameters: InvestmentParameters,
        result: CalculationResult
    ) -> bool:
        """
        Copy formatted result to system clipboard.
        
        Args:
            parameters: Investment parameters
            result: Calculation result
            
        Returns:
            True if successful, False if clipboard unavailable
        """
        try:
            # Format the text
            text = self.format_for_clipboard(parameters, result)
            
            # Create temporary tkinter root for clipboard access
            temp_root = tk.Tk()
            temp_root.withdraw()  # Hide the window
            
            # Clear clipboard and set new content
            temp_root.clipboard_clear()
            temp_root.clipboard_append(text)
            temp_root.update()  # Ensure clipboard is updated
            
            # Clean up
            temp_root.destroy()
            
            return True
            
        except Exception:
            # Clipboard operations may fail in headless environments
            return False
    
    def get_clipboard_content(self) -> Optional[str]:
        """
        Get current clipboard content for testing.
        
        Returns:
            Clipboard content as string, or None if unavailable
        """
        try:
            temp_root = tk.Tk()
            temp_root.withdraw()
            
            content = temp_root.clipboard_get()
            temp_root.destroy()
            
            return content
            
        except Exception:
            return None


class ValidationMessageFormatter:
    """Formatter for validation error messages."""
    
    @staticmethod
    def format_error_list(errors: list) -> str:
        """Format list of validation errors as human-readable string."""
        if not errors:
            return "All inputs are valid."
        
        if len(errors) == 1:
            return f"Error: {errors[0].message}"
        
        lines = ["Multiple errors found:"]
        for i, error in enumerate(errors, 1):
            lines.append(f"{i}. {error.field.title()}: {error.message}")
        
        return "\n".join(lines)
    
    @staticmethod
    def format_field_error(field: str, message: str) -> str:
        """Format single field error message."""
        return f"{field.title()}: {message}"


class HistoryFormatter(OutputFormatter):
    """Formatter for calculation history display."""
    
    def format_history_entry(self, entry) -> str:
        """Format single history entry for display."""
        params = entry.parameters
        result = entry.result
        
        return (
            f"{entry.entry_id:2d}. "
            f"{self.format_currency(params.principal)} at {self.format_percentage(params.annual_rate)} "
            f"({params.compound_frequency.to_display_string()}) "
            f"for {params.time_period} years → "
            f"{self.format_currency(result.final_amount)}"
        )
    
    def format_history_list(self, history) -> list[str]:
        """Format complete history list for display."""
        if history.is_empty():
            return ["No calculations in history"]
        
        lines = []
        for entry in history.get_entries_reversed():
            lines.append(self.format_history_entry(entry))
        
        return lines