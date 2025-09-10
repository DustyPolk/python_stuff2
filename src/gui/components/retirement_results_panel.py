"""
T031: RetirementResultsPanel for GUI tab.

Results panel component for displaying retirement calculation results.
"""
import tkinter as tk
from tkinter import ttk
from typing import Optional, Callable
from decimal import Decimal

from models.retirement.result import RetirementResult
from models.retirement.parameters import RetirementParameters


class RetirementResultsPanel:
    """Results display panel for retirement calculations."""
    
    def __init__(self, parent, export_callback: Callable):
        self.parent = parent
        self.export_callback = export_callback
        
        # Create the main frame
        self.frame = ttk.LabelFrame(parent, text="Retirement Projection Results", padding="10")
        
        # Result variables
        self.projected_savings_var = tk.StringVar(value="$0.00")
        self.monthly_savings_needed_var = tk.StringVar(value="$0.00")
        self.total_contributions_var = tk.StringVar(value="$0.00")
        self.total_employer_match_var = tk.StringVar(value="$0.00")
        self.inflation_adjusted_target_var = tk.StringVar(value="$0.00")
        self.retirement_gap_var = tk.StringVar(value="$0.00")
        self.social_security_var = tk.StringVar(value="$0.00")
        self.years_coverage_var = tk.StringVar(value="0 years")
        self.gap_percentage_var = tk.StringVar(value="0%")
        self.replacement_ratio_var = tk.StringVar(value="0%")
        self.recommendation_var = tk.StringVar(value="Calculate to see recommendation")
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create and layout all result widgets."""
        row = 0
        
        # Main Results Section
        main_label = ttk.Label(self.frame, text="Retirement Savings Projection", style='Title.TLabel')
        main_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 15))
        row += 1
        
        # Projected Savings (highlight this)
        ttk.Label(self.frame, text="Projected Savings at Retirement:", style='Title.TLabel').grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.projected_savings_label = ttk.Label(self.frame, textvariable=self.projected_savings_var, style='Success.TLabel', font=('TkDefaultFont', 14, 'bold'))
        self.projected_savings_label.grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
        row += 1
        
        # Monthly Savings Needed (highlight this)
        ttk.Label(self.frame, text="Monthly Savings Needed:", style='Title.TLabel').grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.monthly_savings_label = ttk.Label(self.frame, textvariable=self.monthly_savings_needed_var, style='Success.TLabel', font=('TkDefaultFont', 12, 'bold'))
        self.monthly_savings_label.grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
        row += 1
        
        # Add separator
        separator = ttk.Separator(self.frame, orient='horizontal')
        separator.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(15, 15))
        row += 1
        
        # Detailed Breakdown Section
        detail_label = ttk.Label(self.frame, text="Detailed Breakdown", style='Title.TLabel')
        detail_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        row += 1
        
        # Total Contributions
        ttk.Label(self.frame, text="Total Personal Contributions:").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        ttk.Label(self.frame, textvariable=self.total_contributions_var).grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
        row += 1
        
        # Total Employer Match
        ttk.Label(self.frame, text="Total Employer Match:").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        ttk.Label(self.frame, textvariable=self.total_employer_match_var).grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
        row += 1
        
        # Inflation-Adjusted Target
        ttk.Label(self.frame, text="Inflation-Adjusted Target:").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        ttk.Label(self.frame, textvariable=self.inflation_adjusted_target_var).grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
        row += 1
        
        # Retirement Gap/Surplus
        ttk.Label(self.frame, text="Retirement Gap/Surplus:").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.retirement_gap_label = ttk.Label(self.frame, textvariable=self.retirement_gap_var)
        self.retirement_gap_label.grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
        row += 1
        
        # Add separator
        separator2 = ttk.Separator(self.frame, orient='horizontal')
        separator2.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(15, 15))
        row += 1
        
        # Social Security Section
        ss_label = ttk.Label(self.frame, text="Social Security Benefits", style='Title.TLabel')
        ss_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        row += 1
        
        ttk.Label(self.frame, text="Estimated Monthly Benefit:").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        ttk.Label(self.frame, textvariable=self.social_security_var).grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
        row += 1
        
        # Add separator
        separator3 = ttk.Separator(self.frame, orient='horizontal')
        separator3.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(15, 15))
        row += 1
        
        # Analysis Section
        analysis_label = ttk.Label(self.frame, text="Analysis", style='Title.TLabel')
        analysis_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        row += 1
        
        # Years of Coverage
        ttk.Label(self.frame, text="Retirement Coverage:").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        ttk.Label(self.frame, textvariable=self.years_coverage_var).grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
        row += 1
        
        # Gap Percentage
        ttk.Label(self.frame, text="Gap Percentage:").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        self.gap_percentage_label = ttk.Label(self.frame, textvariable=self.gap_percentage_var)
        self.gap_percentage_label.grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
        row += 1
        
        # Income Replacement Ratio
        ttk.Label(self.frame, text="Income Replacement Ratio:").grid(row=row, column=0, sticky=tk.W, pady=(0, 5))
        ttk.Label(self.frame, textvariable=self.replacement_ratio_var).grid(row=row, column=1, sticky=tk.W, pady=(0, 5))
        row += 1
        
        # Add separator
        separator4 = ttk.Separator(self.frame, orient='horizontal')
        separator4.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(15, 15))
        row += 1
        
        # Recommendation Section
        rec_label = ttk.Label(self.frame, text="Recommendation", style='Title.TLabel')
        rec_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        row += 1
        
        # Recommendation text (multiline)
        self.recommendation_label = tk.Text(
            self.frame, 
            height=3, 
            width=60, 
            wrap=tk.WORD, 
            state=tk.DISABLED,
            relief=tk.FLAT,
            bg='SystemButtonFace'
        )
        self.recommendation_label.grid(row=row, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))
        row += 1
        
        # Export Button
        self.export_button = ttk.Button(self.frame, text="Copy Results to Clipboard", command=self.export_callback, state=tk.DISABLED)
        self.export_button.grid(row=row, column=0, columnspan=2, pady=(10, 0))
        row += 1
        
        # Configure column weights for stretching
        self.frame.columnconfigure(1, weight=1)
    
    def display_result(self, parameters: RetirementParameters, result: RetirementResult):
        """
        Display retirement calculation results.
        
        Args:
            parameters: The input parameters used for calculation
            result: The retirement calculation result
        """
        # Update main result fields
        self.projected_savings_var.set(result.get_projected_savings_formatted())
        self.monthly_savings_needed_var.set(result.get_monthly_savings_needed_formatted())
        self.total_contributions_var.set(result.get_total_contributions_formatted())
        self.total_employer_match_var.set(result.get_total_employer_match_formatted())
        self.inflation_adjusted_target_var.set(result.get_inflation_adjusted_target_formatted())
        self.retirement_gap_var.set(result.get_retirement_gap_formatted())
        self.social_security_var.set(result.get_social_security_benefit_formatted())
        
        # Update analysis fields
        self.years_coverage_var.set(result.get_years_of_coverage_formatted())
        self.gap_percentage_var.set(result.get_gap_percentage_formatted())
        self.replacement_ratio_var.set(result.get_replacement_ratio_formatted())
        
        # Update recommendation
        self.recommendation_label.config(state=tk.NORMAL)
        self.recommendation_label.delete(1.0, tk.END)
        self.recommendation_label.insert(1.0, result.get_recommendation())
        self.recommendation_label.config(state=tk.DISABLED)
        
        # Style the gap/surplus label based on result
        if result.has_shortfall():
            self.retirement_gap_label.config(style='Error.TLabel')
            self.gap_percentage_label.config(style='Error.TLabel')
        elif result.has_surplus():
            self.retirement_gap_label.config(style='Success.TLabel')
            self.gap_percentage_label.config(style='Success.TLabel')
        else:
            # Break-even
            self.retirement_gap_label.config(style='TLabel')
            self.gap_percentage_label.config(style='TLabel')
        
        # Enable export button
        self.export_button.config(state=tk.NORMAL)
    
    def clear_results(self):
        """Clear all displayed results."""
        self.projected_savings_var.set("$0.00")
        self.monthly_savings_needed_var.set("$0.00")
        self.total_contributions_var.set("$0.00")
        self.total_employer_match_var.set("$0.00")
        self.inflation_adjusted_target_var.set("$0.00")
        self.retirement_gap_var.set("$0.00")
        self.social_security_var.set("$0.00")
        self.years_coverage_var.set("0 years")
        self.gap_percentage_var.set("0%")
        self.replacement_ratio_var.set("0%")
        
        # Clear recommendation
        self.recommendation_label.config(state=tk.NORMAL)
        self.recommendation_label.delete(1.0, tk.END)
        self.recommendation_label.insert(1.0, "Calculate to see recommendation")
        self.recommendation_label.config(state=tk.DISABLED)
        
        # Reset label styles to default
        self.retirement_gap_label.config(style='TLabel')
        self.gap_percentage_label.config(style='TLabel')
        
        # Disable export button
        self.export_button.config(state=tk.DISABLED)
    
    def update_status(self, status_text: str, is_error: bool = False):
        """
        Update status display (if needed).
        
        Args:
            status_text: Status message to display
            is_error: Whether this is an error message
        """
        # This could be used to show status within the results panel
        # For now, we'll rely on the main app's status bar
        pass
    
    def get_export_text(self, parameters: RetirementParameters, result: RetirementResult) -> str:
        """
        Generate formatted text for clipboard export.
        
        Args:
            parameters: The retirement parameters used
            result: The calculation result
            
        Returns:
            Formatted text ready for clipboard
        """
        lines = [
            "Retirement Planning Calculation Results",
            "=" * 45,
            "",
            "Input Parameters:",
            f"  Current Age: {parameters.current_age} years",
            f"  Retirement Age: {parameters.retirement_age} years",
            f"  Years to Retirement: {parameters.years_to_retirement}",
            f"  Current Savings: ${parameters.current_savings:,}",
            f"  Target Annual Income: ${parameters.target_annual_income:,}",
            f"  Expected Return Rate: {parameters.expected_return_rate}%",
            f"  Inflation Rate: {parameters.inflation_rate}%",
            "",
            "Results:",
            f"  Projected Savings: {result.get_projected_savings_formatted()}",
            f"  Monthly Savings Needed: {result.get_monthly_savings_needed_formatted()}",
            f"  Total Contributions: {result.get_total_contributions_formatted()}",
            f"  Total Employer Match: {result.get_total_employer_match_formatted()}",
            f"  Inflation-Adjusted Target: {result.get_inflation_adjusted_target_formatted()}",
            f"  Retirement Gap/Surplus: {result.get_retirement_gap_formatted()}",
            "",
            "Social Security:",
            f"  Monthly Benefit: {result.get_social_security_benefit_formatted()}",
            f"  Annual Benefit: ${result.social_security_benefit * 12:,}",
            "",
            "Analysis:",
            f"  Retirement Coverage: {result.get_years_of_coverage_formatted()}",
            f"  Gap Percentage: {result.get_gap_percentage_formatted()}",
            f"  Income Replacement: {result.get_replacement_ratio_formatted()}",
            "",
            "Recommendation:",
            f"  {result.get_recommendation()}"
        ]
        
        return "\n".join(lines)