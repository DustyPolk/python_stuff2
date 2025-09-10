"""
T030: RetirementInputPanel for GUI tab.

Input panel component for retirement planning calculator.
"""
import tkinter as tk
from tkinter import ttk
from typing import Dict, Optional, Callable


class RetirementInputPanel:
    """Input panel for retirement planning parameters."""
    
    def __init__(self, parent, calculate_callback: Callable, clear_callback: Callable):
        self.parent = parent
        self.calculate_callback = calculate_callback
        self.clear_callback = clear_callback
        
        # Create the main frame
        self.frame = ttk.LabelFrame(parent, text="Retirement Planning", padding="10")
        
        # Input variables
        self.current_age_var = tk.StringVar()
        self.retirement_age_var = tk.StringVar()
        self.current_savings_var = tk.StringVar()
        self.target_income_var = tk.StringVar()
        self.return_rate_var = tk.StringVar(value="7.0")
        self.inflation_rate_var = tk.StringVar(value="3.0")
        self.employer_match_rate_var = tk.StringVar(value="0")
        self.employer_match_limit_var = tk.StringVar(value="0")
        self.current_tax_rate_var = tk.StringVar(value="25")
        self.retirement_tax_rate_var = tk.StringVar(value="22")
        self.include_social_security_var = tk.BooleanVar(value=True)
        
        # Error labels dictionary
        self.error_labels = {}
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create and layout all input widgets."""
        row = 0
        
        # Basic Parameters Section
        basic_label = ttk.Label(self.frame, text="Basic Information", style='Title.TLabel')
        basic_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        row += 1
        
        # Current Age
        ttk.Label(self.frame, text="Current Age (years):").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.current_age_entry = ttk.Entry(self.frame, textvariable=self.current_age_var, width=20)
        self.current_age_entry.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        row += 1
        
        # Retirement Age
        ttk.Label(self.frame, text="Retirement Age (years):").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.retirement_age_entry = ttk.Entry(self.frame, textvariable=self.retirement_age_var, width=20)
        self.retirement_age_entry.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        row += 1
        
        # Current Savings
        ttk.Label(self.frame, text="Current Savings ($):").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.current_savings_entry = ttk.Entry(self.frame, textvariable=self.current_savings_var, width=20)
        self.current_savings_entry.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        row += 1
        
        # Target Annual Income
        ttk.Label(self.frame, text="Target Annual Income ($):").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.target_income_entry = ttk.Entry(self.frame, textvariable=self.target_income_var, width=20)
        self.target_income_entry.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        row += 1
        
        # Add separator
        separator = ttk.Separator(self.frame, orient='horizontal')
        separator.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(15, 15))
        row += 1
        
        # Investment Parameters Section
        investment_label = ttk.Label(self.frame, text="Investment Assumptions", style='Title.TLabel')
        investment_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        row += 1
        
        # Expected Return Rate
        ttk.Label(self.frame, text="Expected Return Rate (%):").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.return_rate_entry = ttk.Entry(self.frame, textvariable=self.return_rate_var, width=20)
        self.return_rate_entry.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        row += 1
        
        # Inflation Rate
        ttk.Label(self.frame, text="Inflation Rate (%):").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.inflation_rate_entry = ttk.Entry(self.frame, textvariable=self.inflation_rate_var, width=20)
        self.inflation_rate_entry.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        row += 1
        
        # Add separator
        separator2 = ttk.Separator(self.frame, orient='horizontal')
        separator2.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(15, 15))
        row += 1
        
        # Employer Match Section
        employer_label = ttk.Label(self.frame, text="Employer 401(k) Match (Optional)", style='Title.TLabel')
        employer_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        row += 1
        
        # Employer Match Rate
        ttk.Label(self.frame, text="Match Rate (%):").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.employer_match_rate_entry = ttk.Entry(self.frame, textvariable=self.employer_match_rate_var, width=20)
        self.employer_match_rate_entry.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        row += 1
        
        # Employer Match Limit
        ttk.Label(self.frame, text="Annual Match Limit ($):").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.employer_match_limit_entry = ttk.Entry(self.frame, textvariable=self.employer_match_limit_var, width=20)
        self.employer_match_limit_entry.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        row += 1
        
        # Add separator
        separator3 = ttk.Separator(self.frame, orient='horizontal')
        separator3.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(15, 15))
        row += 1
        
        # Tax Parameters Section
        tax_label = ttk.Label(self.frame, text="Tax Assumptions (Optional)", style='Title.TLabel')
        tax_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        row += 1
        
        # Current Tax Rate
        ttk.Label(self.frame, text="Current Tax Rate (%):").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.current_tax_rate_entry = ttk.Entry(self.frame, textvariable=self.current_tax_rate_var, width=20)
        self.current_tax_rate_entry.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        row += 1
        
        # Retirement Tax Rate
        ttk.Label(self.frame, text="Retirement Tax Rate (%):").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.retirement_tax_rate_entry = ttk.Entry(self.frame, textvariable=self.retirement_tax_rate_var, width=20)
        self.retirement_tax_rate_entry.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        row += 1
        
        # Social Security Checkbox
        self.social_security_checkbox = ttk.Checkbutton(
            self.frame, 
            text="Include Social Security Benefits", 
            variable=self.include_social_security_var
        )
        self.social_security_checkbox.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(10, 0))
        row += 1
        
        # Buttons
        button_frame = ttk.Frame(self.frame)
        button_frame.grid(row=row, column=0, columnspan=2, pady=(20, 0))
        
        self.calculate_button = ttk.Button(button_frame, text="Calculate Retirement", command=self.calculate_callback)
        self.calculate_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.clear_button = ttk.Button(button_frame, text="Clear All", command=self.clear_callback)
        self.clear_button.pack(side=tk.LEFT)
        
        # Configure column weights for stretching
        self.frame.columnconfigure(1, weight=1)
    
    def get_input_data(self) -> Optional[Dict[str, str]]:
        """
        Get all input data as a dictionary.
        
        Returns:
            Dictionary with all input values, or None if required fields are empty
        """
        # Check required fields
        required_fields = [
            ('current_age', self.current_age_var.get().strip()),
            ('retirement_age', self.retirement_age_var.get().strip()),
            ('current_savings', self.current_savings_var.get().strip()),
            ('target_income', self.target_income_var.get().strip())
        ]
        
        for field_name, value in required_fields:
            if not value:
                return None
        
        return {
            'current_age': self.current_age_var.get().strip(),
            'retirement_age': self.retirement_age_var.get().strip(),
            'current_savings': self.current_savings_var.get().strip(),
            'target_income': self.target_income_var.get().strip(),
            'return_rate': self.return_rate_var.get().strip() or '7.0',
            'inflation_rate': self.inflation_rate_var.get().strip() or '3.0',
            'employer_match_rate': self.employer_match_rate_var.get().strip() or '0',
            'employer_match_limit': self.employer_match_limit_var.get().strip() or '0',
            'current_tax_rate': self.current_tax_rate_var.get().strip() or '25',
            'retirement_tax_rate': self.retirement_tax_rate_var.get().strip() or '22',
            'include_social_security': self.include_social_security_var.get()
        }
    
    def clear_inputs(self):
        """Clear all input fields."""
        self.current_age_var.set("")
        self.retirement_age_var.set("")
        self.current_savings_var.set("")
        self.target_income_var.set("")
        self.return_rate_var.set("7.0")
        self.inflation_rate_var.set("3.0")
        self.employer_match_rate_var.set("0")
        self.employer_match_limit_var.set("0")
        self.current_tax_rate_var.set("25")
        self.retirement_tax_rate_var.set("22")
        self.include_social_security_var.set(True)
        
        self.clear_all_errors()
    
    def show_field_error(self, field_name: str, errors):
        """Show error for a specific field."""
        # Remove existing error label if present
        if field_name in self.error_labels:
            self.error_labels[field_name].destroy()
            del self.error_labels[field_name]
        
        if errors:
            # Show first error
            error_text = errors[0].message if hasattr(errors[0], 'message') else str(errors[0])
            error_label = ttk.Label(self.frame, text=error_text, style='Error.TLabel')
            
            # Position error label based on field
            field_widgets = {
                'current_age': self.current_age_entry,
                'retirement_age': self.retirement_age_entry,
                'current_savings': self.current_savings_entry,
                'target_income': self.target_income_entry,
                'return_rate': self.return_rate_entry,
                'inflation_rate': self.inflation_rate_entry
            }
            
            if field_name in field_widgets:
                widget = field_widgets[field_name]
                info = widget.grid_info()
                row = int(info['row']) + 1
                error_label.grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
                self.error_labels[field_name] = error_label
    
    def clear_all_errors(self):
        """Clear all error labels."""
        for error_label in self.error_labels.values():
            error_label.destroy()
        self.error_labels.clear()
    
    def setup_validation_bindings(self, validate_callback: Callable):
        """Setup validation bindings for real-time validation."""
        # Bind validation to focus out events
        self.current_age_entry.bind('<FocusOut>', lambda e: validate_callback('current_age', self.current_age_var.get()))
        self.retirement_age_entry.bind('<FocusOut>', lambda e: validate_callback('retirement_age', self.retirement_age_var.get()))
        self.current_savings_entry.bind('<FocusOut>', lambda e: validate_callback('current_savings', self.current_savings_var.get()))
        self.target_income_entry.bind('<FocusOut>', lambda e: validate_callback('target_income', self.target_income_var.get()))
        self.return_rate_entry.bind('<FocusOut>', lambda e: validate_callback('return_rate', self.return_rate_var.get()))
        self.inflation_rate_entry.bind('<FocusOut>', lambda e: validate_callback('inflation_rate', self.inflation_rate_var.get()))