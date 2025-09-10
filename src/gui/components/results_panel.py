"""
T029: Create results display panel
Results panel component for showing calculation results.
"""
import tkinter as tk
from tkinter import ttk
from typing import Callable


class ResultsPanel:
    """Panel for displaying calculation results."""
    
    def __init__(self, parent, export_callback: Callable):
        self.parent = parent
        self.export_callback = export_callback
        
        self.frame = ttk.LabelFrame(parent, text="Results", padding="10")
        
        # Result variables
        self.final_amount_var = tk.StringVar()
        self.interest_var = tk.StringVar()
        self.effective_rate_var = tk.StringVar()
        
        # Summary variables for input echo
        self.principal_summary_var = tk.StringVar()
        self.rate_summary_var = tk.StringVar()
        self.frequency_summary_var = tk.StringVar()
        self.years_summary_var = tk.StringVar()
        
        self._create_widgets()
        self._clear_display()
    
    def _create_widgets(self):
        """Create result display widgets."""
        # Input summary section
        summary_frame = ttk.LabelFrame(self.frame, text="Calculation Summary", padding="5")
        summary_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Input echo in smaller text
        ttk.Label(summary_frame, textvariable=self.principal_summary_var, 
                 font=('TkDefaultFont', 9)).pack(anchor=tk.W)
        ttk.Label(summary_frame, textvariable=self.rate_summary_var,
                 font=('TkDefaultFont', 9)).pack(anchor=tk.W)
        ttk.Label(summary_frame, textvariable=self.frequency_summary_var,
                 font=('TkDefaultFont', 9)).pack(anchor=tk.W)
        ttk.Label(summary_frame, textvariable=self.years_summary_var,
                 font=('TkDefaultFont', 9)).pack(anchor=tk.W)
        
        # Results section
        results_frame = ttk.Frame(self.frame)
        results_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Final amount (most prominent)
        ttk.Label(results_frame, text="Final Amount:", font=('TkDefaultFont', 10, 'bold')).pack(anchor=tk.W)
        self.final_amount_label = ttk.Label(results_frame, textvariable=self.final_amount_var,
                                           font=('TkDefaultFont', 14, 'bold'), foreground='green')
        self.final_amount_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Interest earned
        ttk.Label(results_frame, text="Interest Earned:", font=('TkDefaultFont', 10)).pack(anchor=tk.W)
        self.interest_label = ttk.Label(results_frame, textvariable=self.interest_var,
                                       font=('TkDefaultFont', 12), foreground='blue')
        self.interest_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Effective annual rate
        ttk.Label(results_frame, text="Effective Annual Rate:", font=('TkDefaultFont', 10)).pack(anchor=tk.W)
        self.effective_rate_label = ttk.Label(results_frame, textvariable=self.effective_rate_var,
                                            font=('TkDefaultFont', 12))
        self.effective_rate_label.pack(anchor=tk.W, pady=(0, 15))
        
        # Export button
        self.export_button = ttk.Button(self.frame, text="Copy to Clipboard",
                                       command=self.export_callback, width=20)
        self.export_button.pack(pady=5)
    
    def display_result(self, parameters, result):
        """Display calculation results."""
        # Update input summary
        self.principal_summary_var.set(f"Principal: ${parameters.principal:,.2f}")
        self.rate_summary_var.set(f"Rate: {parameters.annual_rate}% per year")
        self.frequency_summary_var.set(f"Compounding: {parameters.compound_frequency.to_display_string()}")
        self.years_summary_var.set(f"Time Period: {parameters.time_period} years")
        
        # Update results
        self.final_amount_var.set(f"${result.final_amount:,.2f}")
        self.interest_var.set(f"${result.total_interest:,.2f}")
        self.effective_rate_var.set(f"{result.effective_rate:.3f}%")
        
        # Enable export button
        self.export_button.configure(state='normal')
    
    def clear_results(self):
        """Clear all displayed results."""
        self._clear_display()
    
    def _clear_display(self):
        """Reset all display variables to empty."""
        # Clear input summary
        self.principal_summary_var.set('')
        self.rate_summary_var.set('')
        self.frequency_summary_var.set('')
        self.years_summary_var.set('')
        
        # Clear results
        self.final_amount_var.set('')
        self.interest_var.set('')
        self.effective_rate_var.set('')
        
        # Disable export button
        self.export_button.configure(state='disabled')