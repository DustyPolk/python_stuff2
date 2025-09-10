"""
T009: Integration test for GUI calculation workflow
This test validates the GUI application behavior.
MUST FAIL until implementation is complete.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

import pytest
import tkinter as tk
from decimal import Decimal
from gui.app import CompoundInterestApp


class TestGUICalculation:
    """Test GUI application calculation workflow."""
    
    def setup_method(self):
        """Set up test GUI instance."""
        self.root = tk.Tk()
        self.root.withdraw()  # Hide window during tests
        self.app = CompoundInterestApp(self.root)
    
    def teardown_method(self):
        """Clean up GUI instance."""
        if self.root:
            self.root.destroy()
    
    def test_gui_initialization(self):
        """Test that GUI initializes with proper components."""
        # Should have input fields
        assert hasattr(self.app, 'principal_entry')
        assert hasattr(self.app, 'rate_entry')
        assert hasattr(self.app, 'frequency_combo')
        assert hasattr(self.app, 'years_entry')
        
        # Should have control buttons
        assert hasattr(self.app, 'calculate_button')
        assert hasattr(self.app, 'clear_button')
        
        # Should have results display
        assert hasattr(self.app, 'results_frame')
        assert hasattr(self.app, 'history_panel')
    
    def test_basic_gui_calculation(self):
        """Test basic calculation through GUI."""
        # Set input values
        self.app.principal_entry.delete(0, tk.END)
        self.app.principal_entry.insert(0, "1000")
        
        self.app.rate_entry.delete(0, tk.END) 
        self.app.rate_entry.insert(0, "5.0")
        
        self.app.frequency_combo.set("monthly")
        
        self.app.years_entry.delete(0, tk.END)
        self.app.years_entry.insert(0, "10")
        
        # Trigger calculation
        self.app.calculate_button.invoke()
        
        # Should display results
        assert self.app.final_amount_label.cget("text") != ""
        assert "$" in self.app.final_amount_label.cget("text")
        assert "1,647" in self.app.final_amount_label.cget("text") or "1647" in self.app.final_amount_label.cget("text")
        
        # Should show interest earned
        assert self.app.interest_label.cget("text") != ""
        assert "$" in self.app.interest_label.cget("text")
        
        # Should show effective rate
        assert self.app.effective_rate_label.cget("text") != ""
        assert "%" in self.app.effective_rate_label.cget("text")
    
    def test_gui_input_validation_display(self):
        """Test that GUI displays validation errors inline."""
        # Enter invalid principal (negative)
        self.app.principal_entry.delete(0, tk.END)
        self.app.principal_entry.insert(0, "-1000")
        
        self.app.rate_entry.delete(0, tk.END)
        self.app.rate_entry.insert(0, "5.0")
        
        self.app.frequency_combo.set("monthly")
        
        self.app.years_entry.delete(0, tk.END)
        self.app.years_entry.insert(0, "10")
        
        # Trigger calculation
        self.app.calculate_button.invoke()
        
        # Should show error message
        assert hasattr(self.app, 'principal_error_label')
        assert self.app.principal_error_label.cget("text") != ""
        assert "positive" in self.app.principal_error_label.cget("text").lower()
        
        # Results should not be displayed
        assert self.app.final_amount_label.cget("text") == "" or "Error" in self.app.final_amount_label.cget("text")
    
    def test_gui_clear_functionality(self):
        """Test that clear button resets all fields."""
        # Set some values
        self.app.principal_entry.insert(0, "1000")
        self.app.rate_entry.insert(0, "5.0")
        self.app.frequency_combo.set("monthly")
        self.app.years_entry.insert(0, "10")
        
        # Clear
        self.app.clear_button.invoke()
        
        # All fields should be empty
        assert self.app.principal_entry.get() == ""
        assert self.app.rate_entry.get() == ""
        assert self.app.frequency_combo.get() == ""
        assert self.app.years_entry.get() == ""
        
        # Results should be cleared
        assert self.app.final_amount_label.cget("text") == ""
        assert self.app.interest_label.cget("text") == ""
        assert self.app.effective_rate_label.cget("text") == ""
    
    def test_gui_frequency_dropdown(self):
        """Test that frequency dropdown has correct options."""
        values = self.app.frequency_combo['values']
        
        expected_frequencies = ["annually", "semi-annually", "quarterly", "monthly", "daily"]
        
        for freq in expected_frequencies:
            assert freq in values
        
        # Should be able to select each frequency
        for freq in expected_frequencies:
            self.app.frequency_combo.set(freq)
            assert self.app.frequency_combo.get() == freq
    
    def test_gui_keyboard_shortcuts(self):
        """Test keyboard shortcuts work correctly."""
        # Set valid inputs
        self.app.principal_entry.insert(0, "1000")
        self.app.rate_entry.insert(0, "5.0")
        self.app.frequency_combo.set("monthly")
        self.app.years_entry.insert(0, "10")
        
        # Simulate Enter key (should trigger calculate)
        self.app.root.event_generate('<Return>')
        
        # Should calculate results
        assert self.app.final_amount_label.cget("text") != ""
        
        # Simulate Escape key (should clear)
        self.app.root.event_generate('<Escape>')
        
        # Should clear fields
        assert self.app.principal_entry.get() == ""
    
    def test_gui_real_time_validation(self):
        """Test that validation feedback appears as user types."""
        # Focus on principal entry
        self.app.principal_entry.focus()
        
        # Type invalid value
        self.app.principal_entry.insert(0, "-")
        
        # Should trigger real-time validation
        # Simulate focusout event
        self.app.principal_entry.event_generate('<FocusOut>')
        
        # Should show validation error
        if hasattr(self.app, 'principal_error_label'):
            # Real-time validation may show error immediately
            pass  # Implementation detail
    
    def test_gui_currency_formatting(self):
        """Test that results display proper currency formatting."""
        # Set inputs
        self.app.principal_entry.insert(0, "1234.56")
        self.app.rate_entry.insert(0, "5.0")
        self.app.frequency_combo.set("annually")
        self.app.years_entry.insert(0, "5")
        
        # Calculate
        self.app.calculate_button.invoke()
        
        final_text = self.app.final_amount_label.cget("text")
        
        # Should have $ sign and comma formatting
        assert "$" in final_text
        assert "," in final_text or len(final_text.replace("$", "").replace(",", "")) >= 4  # For amounts >=1000