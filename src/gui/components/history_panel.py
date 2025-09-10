"""
T030: Create history panel (max 5 items)
History panel component for displaying calculation history.
"""
import tkinter as tk
from tkinter import ttk
from typing import Optional


class HistoryPanel:
    """Panel for displaying calculation history (max 5 items)."""
    
    def __init__(self, parent):
        self.parent = parent
        
        self.frame = ttk.LabelFrame(parent, text="Recent Calculations", padding="10")
        
        # History display
        self.history_text = None
        self.scrollbar = None
        
        self._create_widgets()
        self._show_empty_message()
    
    def _create_widgets(self):
        """Create history display widgets."""
        # Create text widget with scrollbar
        text_frame = ttk.Frame(self.frame)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        # Text widget for history display
        self.history_text = tk.Text(text_frame, height=6, wrap=tk.WORD, 
                                   font=('TkFixedFont', 9), state=tk.DISABLED,
                                   bg='#f0f0f0', relief=tk.SUNKEN, bd=1)
        
        # Scrollbar
        self.scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, 
                                      command=self.history_text.yview)
        self.history_text.configure(yscrollcommand=self.scrollbar.set)
        
        # Layout text and scrollbar
        self.history_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Clear history button
        button_frame = ttk.Frame(self.frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.clear_button = ttk.Button(button_frame, text="Clear History", 
                                      command=self._clear_history, width=15)
        self.clear_button.pack(side=tk.RIGHT)
    
    def update_history(self, history):
        """Update history display with current history."""
        self.history_text.configure(state=tk.NORMAL)
        self.history_text.delete(1.0, tk.END)
        
        if history.is_empty():
            self._show_empty_message()
        else:
            # Get history entries in reverse order (newest first)
            entries = history.get_entries_reversed()
            
            for i, entry in enumerate(entries):
                if i > 0:
                    self.history_text.insert(tk.END, '\n')
                
                # Format: "ID. Principal at Rate% (Frequency) for Years → Final"
                line = self._format_history_entry(entry)
                self.history_text.insert(tk.END, line)
            
            # Enable clear button
            self.clear_button.configure(state='normal')
        
        self.history_text.configure(state=tk.DISABLED)
        
        # Scroll to top to show newest entries
        self.history_text.see(1.0)
    
    def _format_history_entry(self, entry) -> str:
        """Format a single history entry for display."""
        params = entry.parameters
        result = entry.result
        
        return (
            f"{entry.entry_id:2d}. ${params.principal:>8,.0f} at {params.annual_rate:>5}% "
            f"({params.compound_frequency.to_display_string():<13}) "
            f"for {params.time_period:>4} years → ${result.final_amount:>10,.2f}"
        )
    
    def _show_empty_message(self):
        """Show message when history is empty."""
        self.history_text.configure(state=tk.NORMAL)
        self.history_text.delete(1.0, tk.END)
        self.history_text.insert(tk.END, "No calculations yet.\nPerform calculations to see history here.")
        self.history_text.configure(state=tk.DISABLED)
        
        # Disable clear button
        self.clear_button.configure(state='disabled')
    
    def _clear_history(self):
        """Clear all history entries."""
        # This would need to be connected to the main app's history
        # For now, just show empty message
        self._show_empty_message()
        
        # In a full implementation, this would call:
        # self.app.history.clear()
        # self.update_history(self.app.history)
    
    def get_history_text(self) -> str:
        """Get current history text content (for testing)."""
        return self.history_text.get(1.0, tk.END).strip()