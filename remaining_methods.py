    def _on_clear(self):
        """Handle clear button click based on current tab."""
        if self.calculation_mode == "investment":
            self._on_clear_investment()
        elif self.calculation_mode == "loan":
            self._on_clear_loan()
    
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
            import tkinter as tk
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