"""
T028: Create input fields panel
Input panel component with validation feedback.
"""
import tkinter as tk
from tkinter import ttk
from typing import Dict, List, Optional, Callable


class InputPanel:
    """Input panel for investment parameters."""
    
    def __init__(self, parent, calculate_callback: Callable, clear_callback: Callable):
        self.parent = parent
        self.calculate_callback = calculate_callback
        self.clear_callback = clear_callback
        
        self.frame = ttk.LabelFrame(parent, text="Investment Parameters", padding="10")
        
        # Input variables
        self.principal_var = tk.StringVar()
        self.rate_var = tk.StringVar()
        self.frequency_var = tk.StringVar()
        self.years_var = tk.StringVar()
        
        # Error label variables
        self.principal_error_var = tk.StringVar()
        self.rate_error_var = tk.StringVar()
        self.frequency_error_var = tk.StringVar()
        self.years_error_var = tk.StringVar()
        
        self._create_widgets()
        self._setup_layout()
    
    def _create_widgets(self):
        """Create input widgets."""
        # Principal amount
        ttk.Label(self.frame, text="Principal Amount ($):").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.principal_entry = ttk.Entry(self.frame, textvariable=self.principal_var, width=15)
        self.principal_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=2, padx=(5, 0))
        self.principal_error_label = ttk.Label(self.frame, textvariable=self.principal_error_var, 
                                             style='Error.TLabel', font=('TkDefaultFont', 8))
        self.principal_error_label.grid(row=1, column=0, columnspan=2, sticky=tk.W)
        
        # Annual interest rate
        ttk.Label(self.frame, text="Annual Rate (%):").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.rate_entry = ttk.Entry(self.frame, textvariable=self.rate_var, width=15)
        self.rate_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=2, padx=(5, 0))
        self.rate_error_label = ttk.Label(self.frame, textvariable=self.rate_error_var,
                                        style='Error.TLabel', font=('TkDefaultFont', 8))
        self.rate_error_label.grid(row=3, column=0, columnspan=2, sticky=tk.W)
        
        # Compound frequency
        ttk.Label(self.frame, text="Compounding:").grid(row=4, column=0, sticky=tk.W, pady=2)
        self.frequency_combo = ttk.Combobox(self.frame, textvariable=self.frequency_var, 
                                          width=12, state='readonly')
        self.frequency_combo['values'] = ('annually', 'semi-annually', 'quarterly', 'monthly', 'daily')
        self.frequency_combo.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=2, padx=(5, 0))
        self.frequency_error_label = ttk.Label(self.frame, textvariable=self.frequency_error_var,
                                             style='Error.TLabel', font=('TkDefaultFont', 8))
        self.frequency_error_label.grid(row=5, column=0, columnspan=2, sticky=tk.W)
        
        # Time period
        ttk.Label(self.frame, text="Time Period (years):").grid(row=6, column=0, sticky=tk.W, pady=2)
        self.years_entry = ttk.Entry(self.frame, textvariable=self.years_var, width=15)
        self.years_entry.grid(row=6, column=1, sticky=(tk.W, tk.E), pady=2, padx=(5, 0))
        self.years_error_label = ttk.Label(self.frame, textvariable=self.years_error_var,
                                         style='Error.TLabel', font=('TkDefaultFont', 8))
        self.years_error_label.grid(row=7, column=0, columnspan=2, sticky=tk.W)
        
        # Buttons
        button_frame = ttk.Frame(self.frame)
        button_frame.grid(row=8, column=0, columnspan=2, pady=(20, 0))
        
        self.calculate_button = ttk.Button(button_frame, text="Calculate", 
                                         command=self.calculate_callback, width=12)
        self.calculate_button.pack(side=tk.LEFT, padx=(0, 5))
        
        self.clear_button = ttk.Button(button_frame, text="Clear", 
                                     command=self.clear_callback, width=12)
        self.clear_button.pack(side=tk.LEFT)
        
        # Set default focus and selection behavior
        self.principal_entry.bind('<FocusIn>', self._on_focus_in)
        self.rate_entry.bind('<FocusIn>', self._on_focus_in)
        self.years_entry.bind('<FocusIn>', self._on_focus_in)
        
    def _setup_layout(self):
        """Configure grid layout."""
        self.frame.columnconfigure(1, weight=1)
    
    def _on_focus_in(self, event):
        """Handle focus in event - select all text for easy editing."""
        event.widget.select_range(0, tk.END)
    
    def setup_validation_bindings(self, validate_callback: Callable):
        """Setup validation bindings for real-time feedback."""
        self.validate_callback = validate_callback
        
        self.principal_entry.bind('<FocusOut>', 
                                lambda e: self.validate_callback('principal', self.principal_var.get()))
        self.rate_entry.bind('<FocusOut>',
                           lambda e: self.validate_callback('rate', self.rate_var.get()))
        self.years_entry.bind('<FocusOut>',
                            lambda e: self.validate_callback('years', self.years_var.get()))
    
    def show_field_error(self, field: str, errors: List) -> None:
        """Show validation error for a specific field."""
        error_vars = {
            'principal': self.principal_error_var,
            'rate': self.rate_error_var,
            'frequency': self.frequency_error_var,
            'years': self.years_error_var
        }
        
        if field in error_vars:
            if errors:
                error_vars[field].set(errors[0].message)
            else:
                error_vars[field].set('')
    
    def clear_all_errors(self):
        """Clear all error messages."""
        self.principal_error_var.set('')
        self.rate_error_var.set('')
        self.frequency_error_var.set('')
        self.years_error_var.set('')
    
    def get_input_data(self) -> Optional[Dict[str, str]]:
        """Get current input data as dictionary."""
        principal = self.principal_var.get().strip()
        rate = self.rate_var.get().strip()
        frequency = self.frequency_var.get().strip()
        years = self.years_var.get().strip()
        
        if not all([principal, rate, frequency, years]):
            return None
        
        return {
            'principal': principal,
            'rate': rate,
            'frequency': frequency,
            'years': years
        }
    
    def clear_inputs(self):
        """Clear all input fields."""
        self.principal_var.set('')
        self.rate_var.set('')
        self.frequency_var.set('')
        self.years_var.set('')
        self.clear_all_errors()
    
    def set_input_data(self, principal: str, rate: str, frequency: str, years: str):
        """Set input data (useful for testing or loading presets)."""
        self.principal_var.set(principal)
        self.rate_var.set(rate)
        self.frequency_var.set(frequency)
        self.years_var.set(years)