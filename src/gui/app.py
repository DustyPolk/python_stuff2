"""
T027: Create main application window
T036: Add keyboard shortcuts (Enter=calculate, Esc=clear)
Main GUI application for compound interest calculator.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from decimal import Decimal
from typing import Optional
from services.calculator import CompoundInterestCalculator
from services.validator import InputValidator
from services.formatter import ClipboardExporter, HistoryFormatter
from services.retirement.calculator import RetirementCalculatorService
from models.investment import InvestmentParameters
from models.frequency import CompoundFrequency
from models.history import CalculationHistory
from gui.components.input_panel import InputPanel
from gui.components.results_panel import ResultsPanel
from gui.components.history_panel import HistoryPanel
from gui.components.retirement_input_panel import RetirementInputPanel
from gui.components.retirement_results_panel import RetirementResultsPanel


class CompoundInterestApp:
    """Main GUI application for compound interest calculator."""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Financial Calculator")
        self.root.geometry("850x650")
        self.root.resizable(True, True)
        
        # Services
        self.calculator = CompoundInterestCalculator()
        self.retirement_calculator = RetirementCalculatorService()
        self.validator = InputValidator()
        self.clipboard_exporter = ClipboardExporter()
        self.history = CalculationHistory()
        
        # Current calculation result
        self.current_parameters: Optional[InvestmentParameters] = None
        self.current_result = None
        self.current_loan_result = None
        self.current_retirement_parameters = None
        self.current_retirement_result = None
        
        # Current calculation mode
        self.calculation_mode = "investment"  # "investment", "loan", or "retirement"
        
        # Setup UI
        self._create_widgets()
        self._setup_bindings()
        self._setup_styling()
        
        # Focus on first input
        self.investment_input_panel.principal_entry.focus()
    
    def _create_widgets(self):
        """Create and layout all GUI widgets."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights for resizing
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(0, weight=1)
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Investment Calculator Tab
        self._create_investment_tab()
        
        # Loan Payment Calculator Tab
        self._create_loan_tab()
        
        # Retirement Planning Calculator Tab
        self._create_retirement_tab()
        
        # Status bar at bottom
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Bind tab change event
        self.notebook.bind('<<NotebookTabChanged>>', self._on_tab_changed)
    
    def _create_investment_tab(self):
        """Create the investment calculator tab."""
        # Investment tab frame
        investment_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(investment_frame, text="Investment Calculator")
        
        # Configure grid weights
        investment_frame.columnconfigure(1, weight=1)
        investment_frame.rowconfigure(1, weight=1)
        
        # Input panel (left side)
        self.investment_input_panel = InputPanel(investment_frame, self._on_calculate_investment, self._on_clear_investment)
        self.investment_input_panel.frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Results panel (top right)
        self.investment_results_panel = ResultsPanel(investment_frame, self._on_export_to_clipboard)
        self.investment_results_panel.frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # History panel (bottom right)
        self.investment_history_panel = HistoryPanel(investment_frame)
        self.investment_history_panel.frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
    
    def _create_loan_tab(self):
        """Create the loan payment calculator tab."""
        # Loan tab frame
        loan_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(loan_frame, text="Loan Payment Calculator")
        
        # Configure grid weights
        loan_frame.columnconfigure(1, weight=1)
        loan_frame.rowconfigure(1, weight=1)
        
        # Loan input panel (simplified - no frequency selection)
        self.loan_input_panel = self._create_loan_input_panel(loan_frame)
        self.loan_input_panel.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Loan results panel
        self.loan_results_panel = self._create_loan_results_panel(loan_frame)
        self.loan_results_panel.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Loan history panel (simplified)
        loan_history_label = ttk.Label(loan_frame, text="Recent Loan Calculations", style='Title.TLabel')
        loan_history_label.grid(row=1, column=1, sticky=(tk.W,), pady=(10, 5))
        
        self.loan_history_text = tk.Text(loan_frame, height=8, width=50, wrap=tk.WORD, state=tk.DISABLED)
        loan_history_scroll = ttk.Scrollbar(loan_frame, orient=tk.VERTICAL, command=self.loan_history_text.yview)
        self.loan_history_text.configure(yscrollcommand=loan_history_scroll.set)
        self.loan_history_text.grid(row=2, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 0))
        loan_history_scroll.grid(row=2, column=2, sticky=(tk.N, tk.S))
    
    def _create_retirement_tab(self):
        """Create the retirement planning calculator tab."""
        # Retirement tab frame
        retirement_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(retirement_frame, text="Retirement Planning")
        
        # Configure grid weights
        retirement_frame.columnconfigure(1, weight=1)
        retirement_frame.rowconfigure(1, weight=1)
        
        # Retirement input panel (left side)
        self.retirement_input_panel = RetirementInputPanel(retirement_frame, self._on_calculate_retirement, self._on_clear_retirement)
        self.retirement_input_panel.frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Retirement results panel (right side)
        self.retirement_results_panel = RetirementResultsPanel(retirement_frame, self._on_export_retirement_to_clipboard)
        self.retirement_results_panel.frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Retirement history panel (bottom right) - simplified for now
        retirement_history_label = ttk.Label(retirement_frame, text="Recent Retirement Calculations", style='Title.TLabel')
        retirement_history_label.grid(row=1, column=1, sticky=(tk.W,), pady=(10, 5))
        
        self.retirement_history_text = tk.Text(retirement_frame, height=6, width=60, wrap=tk.WORD, state=tk.DISABLED)
        retirement_history_scroll = ttk.Scrollbar(retirement_frame, orient=tk.VERTICAL, command=self.retirement_history_text.yview)
        self.retirement_history_text.configure(yscrollcommand=retirement_history_scroll.set)
        self.retirement_history_text.grid(row=2, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 0))
        retirement_history_scroll.grid(row=2, column=2, sticky=(tk.N, tk.S))
    
    def _create_loan_input_panel(self, parent):
        """Create input panel for loan calculations."""
        frame = ttk.LabelFrame(parent, text="Loan Details", padding="10")
        
        # Loan Amount
        ttk.Label(frame, text="Loan Amount ($):").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.loan_amount_var = tk.StringVar()
        self.loan_amount_entry = ttk.Entry(frame, textvariable=self.loan_amount_var, width=20)
        self.loan_amount_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Interest Rate
        ttk.Label(frame, text="Annual Interest Rate (%):").grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        self.loan_rate_var = tk.StringVar()
        self.loan_rate_entry = ttk.Entry(frame, textvariable=self.loan_rate_var, width=20)
        self.loan_rate_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Loan Term
        ttk.Label(frame, text="Loan Term (years):").grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        self.loan_years_var = tk.StringVar()
        self.loan_years_entry = ttk.Entry(frame, textvariable=self.loan_years_var, width=20)
        self.loan_years_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=(15, 0))
        
        self.loan_calculate_button = ttk.Button(button_frame, text="Calculate Payment", command=self._on_calculate_loan)
        self.loan_calculate_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.loan_clear_button = ttk.Button(button_frame, text="Clear", command=self._on_clear_loan)
        self.loan_clear_button.pack(side=tk.LEFT)
        
        # Configure column weight for stretching
        frame.columnconfigure(1, weight=1)
        
        return frame
    
    def _create_loan_results_panel(self, parent):
        """Create results panel for loan calculations."""
        frame = ttk.LabelFrame(parent, text="Payment Results", padding="10")
        
        # Monthly Payment
        ttk.Label(frame, text="Monthly Payment:", style='Title.TLabel').grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        self.loan_monthly_payment_var = tk.StringVar(value="$0.00")
        self.loan_monthly_payment_label = ttk.Label(frame, textvariable=self.loan_monthly_payment_var, style='Success.TLabel', font=('TkDefaultFont', 14, 'bold'))
        self.loan_monthly_payment_label.grid(row=0, column=1, sticky=tk.W, pady=(0, 10))
        
        # Total Amount Paid
        ttk.Label(frame, text="Total Amount Paid:").grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        self.loan_total_paid_var = tk.StringVar(value="$0.00")
        ttk.Label(frame, textvariable=self.loan_total_paid_var).grid(row=1, column=1, sticky=tk.W, pady=(0, 5))
        
        # Total Interest Paid
        ttk.Label(frame, text="Total Interest Paid:").grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        self.loan_total_interest_var = tk.StringVar(value="$0.00")
        ttk.Label(frame, textvariable=self.loan_total_interest_var).grid(row=2, column=1, sticky=tk.W, pady=(0, 5))
        
        # Number of Payments
        ttk.Label(frame, text="Number of Payments:").grid(row=3, column=0, sticky=tk.W, pady=(0, 5))
        self.loan_payments_var = tk.StringVar(value="0")
        ttk.Label(frame, textvariable=self.loan_payments_var).grid(row=3, column=1, sticky=tk.W, pady=(0, 5))
        
        # Effective Rate
        ttk.Label(frame, text="Effective Annual Rate:").grid(row=4, column=0, sticky=tk.W, pady=(0, 5))
        self.loan_effective_rate_var = tk.StringVar(value="0.00%")
        ttk.Label(frame, textvariable=self.loan_effective_rate_var).grid(row=4, column=1, sticky=tk.W, pady=(0, 5))
        
        # Export button
        self.loan_export_button = ttk.Button(frame, text="Copy to Clipboard", command=self._on_export_loan_to_clipboard, state=tk.DISABLED)
        self.loan_export_button.grid(row=5, column=0, columnspan=2, pady=(15, 0))
        
        return frame
    
    def _setup_bindings(self):
        """Setup keyboard shortcuts and event bindings."""
        # Global keyboard shortcuts
        self.root.bind('<Return>', lambda e: self._on_calculate())
        self.root.bind('<KP_Enter>', lambda e: self._on_calculate())
        self.root.bind('<Escape>', lambda e: self._on_clear())
        self.root.bind('<Control-c>', lambda e: self._on_export_to_clipboard())
        
        # Input validation on focus out
        self.investment_input_panel.setup_validation_bindings(self._validate_field)
    
    def _on_tab_changed(self, event):
        """Handle tab change event."""
        selected_tab = self.notebook.index(self.notebook.select())
        if selected_tab == 0:
            self.calculation_mode = "investment"
        elif selected_tab == 1:
            self.calculation_mode = "loan"
        elif selected_tab == 2:
            self.calculation_mode = "retirement"
    
    def _setup_styling(self):
        """Configure ttk styling."""
        style = ttk.Style()
        
        # Configure styles for better appearance
        style.configure('Title.TLabel', font=('TkDefaultFont', 12, 'bold'))
        style.configure('Error.TLabel', foreground='red', font=('TkDefaultFont', 9))
        style.configure('Success.TLabel', foreground='green', font=('TkDefaultFont', 10, 'bold'))
    
    def _validate_field(self, field_name: str, value: str) -> bool:
        """Validate individual field and show inline error if needed."""
        try:
            if field_name == 'principal':
                principal = Decimal(value) if value else Decimal('0')
                errors = self.validator._validate_principal(principal)
                self.investment_input_panel.show_field_error('principal', errors)
                return len(errors) == 0
                
            elif field_name == 'rate':
                rate = Decimal(value) if value else Decimal('0')
                errors = self.validator._validate_annual_rate(rate)
                self.investment_input_panel.show_field_error('rate', errors)
                return len(errors) == 0
                
            elif field_name == 'years':
                years = Decimal(value) if value else Decimal('0')
                errors = self.validator._validate_time_period(years)
                self.investment_input_panel.show_field_error('years', errors)
                return len(errors) == 0
                
            return True
            
        except Exception:
            # Invalid format
            if field_name in ['principal', 'rate', 'years']:
                error = self.validator.ValidationError(field_name, f"{field_name.title()} must be a valid number")
                self.investment_input_panel.show_field_error(field_name, [error])
            return False
    
    def _on_calculate(self):
        """Handle calculate button click based on current tab."""
        if self.calculation_mode == "investment":
            self._on_calculate_investment()
        elif self.calculation_mode == "loan":
            self._on_calculate_loan()
        elif self.calculation_mode == "retirement":
            self._on_calculate_retirement()
    
    def _on_calculate_investment(self):
        """Handle investment calculation."""
        try:
            self.status_var.set("Calculating...")
            self.root.update_idletasks()
            
            # Get and validate inputs
            input_data = self.investment_input_panel.get_input_data()
            if not input_data:
                self.status_var.set("Please fill in all fields")
                return
            
            # Create parameters
            parameters = InvestmentParameters(
                principal=Decimal(input_data['principal']),
                annual_rate=Decimal(input_data['rate']),
                compound_frequency=CompoundFrequency.from_string(input_data['frequency']),
                time_period=Decimal(input_data['years'])
            )
            
            # Validate parameters
            self.validator.validate(parameters)
            
            # Calculate result
            result = self.calculator.calculate(parameters)
            
            # Store current calculation
            self.current_parameters = parameters
            self.current_result = result
            
            # Update displays
            self.investment_results_panel.display_result(parameters, result)
            
            # Add to history
            entry = self.history.add_calculation(parameters, result)
            self.investment_history_panel.update_history(self.history)
            
            # Clear any previous error messages
            self.investment_input_panel.clear_all_errors()
            
            self.status_var.set(f"Calculation complete - Final Amount: ${result.final_amount:,.2f}")
            
        except ValueError as e:
            # Validation error
            messagebox.showerror("Input Error", str(e))
            self.status_var.set("Input validation failed")
            
        except Exception as e:
            # Calculation error
            messagebox.showerror("Calculation Error", f"Failed to calculate: {str(e)}")
            self.status_var.set("Calculation failed")
    
    def _on_calculate_loan(self):
        """Handle loan payment calculation."""
        try:
            self.status_var.set("Calculating loan payment...")
            self.root.update_idletasks()
            
            # Get loan inputs
            loan_amount = self.loan_amount_var.get().strip()
            rate = self.loan_rate_var.get().strip()
            years = self.loan_years_var.get().strip()
            
            if not all([loan_amount, rate, years]):
                self.status_var.set("Please fill in all loan fields")
                messagebox.showwarning("Missing Data", "Please fill in all loan fields")
                return
            
            # Create parameters for loan calculation
            parameters = InvestmentParameters(
                principal=Decimal(loan_amount),
                annual_rate=Decimal(rate),
                compound_frequency=CompoundFrequency.MONTHLY,  # Loans use monthly
                time_period=Decimal(years)
            )
            
            # Validate parameters
            self.validator.validate(parameters)
            
            # Calculate loan payment
            result = self.calculator.calculate_loan_payment(parameters)
            
            # Store current calculation
            self.current_loan_result = result
            
            # Update loan results display
            self.loan_monthly_payment_var.set(result.get_monthly_payment_formatted())
            self.loan_total_paid_var.set(result.get_total_amount_paid_formatted())
            self.loan_total_interest_var.set(result.get_total_interest_paid_formatted())
            self.loan_payments_var.set(str(result.number_of_payments))
            self.loan_effective_rate_var.set(result.get_effective_rate_formatted())
            
            # Enable export button
            self.loan_export_button.config(state=tk.NORMAL)
            
            # Add to loan history
            self._add_to_loan_history(result)
            
            self.status_var.set(f"Loan calculated - Monthly Payment: {result.get_monthly_payment_formatted()}")
            
        except ValueError as e:
            # Validation error
            messagebox.showerror("Input Error", str(e))
            self.status_var.set("Loan input validation failed")
            
        except Exception as e:
            # Calculation error
            messagebox.showerror("Calculation Error", f"Failed to calculate loan: {str(e)}")
            self.status_var.set("Loan calculation failed")
    
    def _on_clear(self):
        """Handle clear button click based on current tab."""
        if self.calculation_mode == "investment":
            self._on_clear_investment()
        elif self.calculation_mode == "loan":
            self._on_clear_loan()
        elif self.calculation_mode == "retirement":
            self._on_clear_retirement()
    
    def _on_clear_investment(self):
        """Handle clear investment inputs."""
        self.investment_input_panel.clear_inputs()
        self.investment_results_panel.clear_results()
        self.investment_input_panel.clear_all_errors()
        
        self.current_parameters = None
        self.current_result = None
        
        self.status_var.set("Ready")
        
        # Focus on first input
        self.investment_input_panel.principal_entry.focus()
    
    def _on_clear_loan(self):
        """Handle clear loan inputs."""
        self.loan_amount_var.set("")
        self.loan_rate_var.set("")
        self.loan_years_var.set("")
        
        # Clear loan results
        self.loan_monthly_payment_var.set("$0.00")
        self.loan_total_paid_var.set("$0.00")
        self.loan_total_interest_var.set("$0.00")
        self.loan_payments_var.set("0")
        self.loan_effective_rate_var.set("0.00%")
        
        # Disable export button
        self.loan_export_button.config(state=tk.DISABLED)
        
        self.current_loan_result = None
        self.status_var.set("Ready")
        
        # Focus on first input
        self.loan_amount_entry.focus()
    
    def _on_export_to_clipboard(self):
        """Handle export to clipboard based on current tab."""
        if self.calculation_mode == "investment":
            self._on_export_investment_to_clipboard()
        elif self.calculation_mode == "loan":
            self._on_export_loan_to_clipboard()
        elif self.calculation_mode == "retirement":
            self._on_export_retirement_to_clipboard()
    
    def _on_export_investment_to_clipboard(self):
        """Handle export investment results to clipboard."""
        if not self.current_parameters or not self.current_result:
            messagebox.showwarning("No Data", "No calculation to export. Please calculate first.")
            return
        
        try:
            success = self.clipboard_exporter.copy_to_clipboard(
                self.current_parameters, 
                self.current_result
            )
            
            if success:
                self.status_var.set("Results copied to clipboard")
                # Show temporary success message
                self.root.after(3000, lambda: self.status_var.set("Ready"))
            else:
                messagebox.showerror("Export Failed", "Unable to access clipboard")
                
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export: {str(e)}")
    
    def _on_export_loan_to_clipboard(self):
        """Handle export loan results to clipboard."""
        if not self.current_loan_result:
            messagebox.showwarning("No Data", "No loan calculation to export. Please calculate first.")
            return
        
        try:
            # Create loan export text
            lines = [
                "Loan Payment Calculation",
                "========================",
                f"Loan Amount: {self.current_loan_result.get_loan_amount_formatted()}",
                f"Interest Rate: {self.current_loan_result.get_effective_rate_formatted()}",
                f"Loan Term: {self.current_loan_result.number_of_payments // 12} years",
                "",
                "Results:",
                f"Monthly Payment: {self.current_loan_result.get_monthly_payment_formatted()}",
                f"Total Amount Paid: {self.current_loan_result.get_total_amount_paid_formatted()}",
                f"Total Interest Paid: {self.current_loan_result.get_total_interest_paid_formatted()}",
                f"Number of Payments: {self.current_loan_result.number_of_payments}"
            ]
            
            text = "\n".join(lines)
            
            # Copy to clipboard using tkinter
            temp_root = tk.Tk()
            temp_root.withdraw()
            temp_root.clipboard_clear()
            temp_root.clipboard_append(text)
            temp_root.update()
            temp_root.destroy()
            
            self.status_var.set("Loan results copied to clipboard")
            # Show temporary success message
            self.root.after(3000, lambda: self.status_var.set("Ready"))
                
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export loan results: {str(e)}")
    
    def _add_to_loan_history(self, result):
        """Add loan calculation to history."""
        self.loan_history_text.config(state=tk.NORMAL)
        
        # Format the entry
        entry_text = f"${result.loan_amount:,.0f} @ {result.effective_rate:.2f}% for {result.number_of_payments//12} years → {result.get_monthly_payment_formatted()}/month\n"
        
        # Insert at the beginning
        self.loan_history_text.insert("1.0", entry_text)
        
        # Keep only last 5 entries
        lines = self.loan_history_text.get("1.0", tk.END).splitlines()
        if len(lines) > 6:  # 5 entries + empty line at end
            self.loan_history_text.delete("6.0", tk.END)
        
        self.loan_history_text.config(state=tk.DISABLED)
    
    def _on_calculate_retirement(self):
        """Handle retirement planning calculation."""
        try:
            self.status_var.set("Calculating retirement plan...")
            self.root.update_idletasks()
            
            # Get retirement inputs
            input_data = self.retirement_input_panel.get_input_data()
            if not input_data:
                self.status_var.set("Please fill in required retirement fields")
                messagebox.showwarning("Missing Data", "Please fill in all required retirement planning fields")
                return
            
            # Import retirement models
            from models.retirement.parameters import RetirementParameters
            from models.retirement.account_contribution import AccountContribution
            from models.retirement.account_type import AccountType
            
            # Create retirement parameters
            parameters = RetirementParameters(
                current_age=Decimal(input_data['current_age']),
                retirement_age=Decimal(input_data['retirement_age']),
                current_savings=Decimal(input_data['current_savings']),
                target_annual_income=Decimal(input_data['target_income']),
                expected_return_rate=Decimal(input_data['return_rate']),
                inflation_rate=Decimal(input_data['inflation_rate']),
                current_tax_rate=Decimal(input_data['current_tax_rate']),
                retirement_tax_rate=Decimal(input_data['retirement_tax_rate'])
            )
            
            # Add employer match if specified
            if float(input_data['employer_match_rate']) > 0:
                account_contribution = AccountContribution(
                    account_type=AccountType.TRADITIONAL_401K,
                    monthly_contribution=Decimal('1000'),  # Default for match calculation
                    employer_match_rate=Decimal(input_data['employer_match_rate']),
                    employer_match_limit=Decimal(input_data['employer_match_limit']),
                    contribution_limit=Decimal('23000')  # 2024 401k limit
                )
                parameters.add_account_contribution(account_contribution)
            
            # Calculate retirement projection
            result = self.retirement_calculator.calculate_retirement_projection(parameters)
            
            # Handle Social Security option
            if not input_data['include_social_security']:
                result.social_security_benefit = Decimal('0')
            
            # Store current calculation
            self.current_retirement_parameters = parameters
            self.current_retirement_result = result
            
            # Update retirement results display
            self.retirement_results_panel.display_result(parameters, result)
            
            # Add to retirement history
            self._add_to_retirement_history(result)
            
            self.status_var.set(f"Retirement calculated - Monthly savings needed: {result.get_monthly_savings_needed_formatted()}")
            
        except ValueError as e:
            # Validation error
            messagebox.showerror("Input Error", str(e))
            self.status_var.set("Retirement input validation failed")
            
        except Exception as e:
            # Calculation error
            messagebox.showerror("Calculation Error", f"Failed to calculate retirement plan: {str(e)}")
            self.status_var.set("Retirement calculation failed")
    
    def _on_clear_retirement(self):
        """Handle clear retirement inputs."""
        self.retirement_input_panel.clear_inputs()
        self.retirement_results_panel.clear_results()
        self.retirement_input_panel.clear_all_errors()
        
        self.current_retirement_parameters = None
        self.current_retirement_result = None
        
        self.status_var.set("Ready")
        
        # Focus on first input
        self.retirement_input_panel.current_age_entry.focus()
    
    def _on_export_retirement_to_clipboard(self):
        """Handle export retirement results to clipboard."""
        if not self.current_retirement_parameters or not self.current_retirement_result:
            messagebox.showwarning("No Data", "No retirement calculation to export. Please calculate first.")
            return
        
        try:
            # Get formatted export text
            text = self.retirement_results_panel.get_export_text(
                self.current_retirement_parameters, 
                self.current_retirement_result
            )
            
            # Copy to clipboard using tkinter
            temp_root = tk.Tk()
            temp_root.withdraw()
            temp_root.clipboard_clear()
            temp_root.clipboard_append(text)
            temp_root.update()
            temp_root.destroy()
            
            self.status_var.set("Retirement results copied to clipboard")
            # Show temporary success message
            self.root.after(3000, lambda: self.status_var.set("Ready"))
                
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export retirement results: {str(e)}")
    
    def _add_to_retirement_history(self, result):
        """Add retirement calculation to history."""
        self.retirement_history_text.config(state=tk.NORMAL)
        
        # Format the entry
        entry_text = f"Age {self.current_retirement_parameters.current_age} → {self.current_retirement_parameters.retirement_age}: "
        entry_text += f"{result.get_monthly_savings_needed_formatted()}/month needed, "
        entry_text += f"{result.get_projected_savings_formatted()} projected\n"
        
        # Insert at the beginning
        self.retirement_history_text.insert("1.0", entry_text)
        
        # Keep only last 4 entries
        lines = self.retirement_history_text.get("1.0", tk.END).splitlines()
        if len(lines) > 5:  # 4 entries + empty line at end
            self.retirement_history_text.delete("5.0", tk.END)
        
        self.retirement_history_text.config(state=tk.DISABLED)
    
    # Properties for test access (investment tab)
    @property
    def principal_entry(self):
        return self.investment_input_panel.principal_entry
    
    @property
    def rate_entry(self):
        return self.investment_input_panel.rate_entry
    
    @property
    def frequency_combo(self):
        return self.investment_input_panel.frequency_combo
    
    @property
    def years_entry(self):
        return self.investment_input_panel.years_entry
    
    @property
    def calculate_button(self):
        return self.investment_input_panel.calculate_button
    
    @property
    def clear_button(self):
        return self.investment_input_panel.clear_button
    
    @property
    def results_frame(self):
        return self.investment_results_panel.frame
    
    @property
    def history_panel_widget(self):
        return self.investment_history_panel
    
    @property
    def final_amount_label(self):
        return self.investment_results_panel.final_amount_label
    
    @property
    def interest_label(self):
        return self.investment_results_panel.interest_label
    
    @property
    def effective_rate_label(self):
        return self.investment_results_panel.effective_rate_label