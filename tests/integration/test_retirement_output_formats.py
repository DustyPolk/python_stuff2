"""
Integration test for multiple output formats (Quickstart Scenario 5).
This test MUST FAIL initially as output formatting doesn't exist yet.
"""
import pytest
import subprocess
import json
import csv
import io


class TestRetirementOutputFormats:
    """Integration test for Quickstart Scenario 5: Multiple output formats."""
    
    @pytest.fixture
    def base_args(self):
        return [
            '--current-age', '30',
            '--retirement-age', '65',
            '--current-savings', '25000',
            '--target-income', '80000'
        ]
    
    def test_text_format_output(self, base_args):
        """T012: Test text format output is human readable."""
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement'
        ] + base_args + ['--format', 'text'], capture_output=True, text=True)
        
        assert result.returncode == 0
        assert 'Monthly savings needed' in result.stdout
        assert '$' in result.stdout
    
    def test_json_format_output(self, base_args):
        """T012: Test JSON format output is valid and complete."""
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement'
        ] + base_args + ['--format', 'json'], capture_output=True, text=True)
        
        assert result.returncode == 0
        data = json.loads(result.stdout)
        assert 'projected_savings' in data
        assert 'monthly_savings_needed' in data
    
    def test_csv_format_output(self, base_args):
        """T012: Test CSV format output is importable."""
        result = subprocess.run([
            'python', '-m', 'src.lib.calculator_lib', 'retirement'
        ] + base_args + ['--format', 'csv'], capture_output=True, text=True)
        
        assert result.returncode == 0
        
        # Verify CSV structure
        csv_reader = csv.reader(io.StringIO(result.stdout))
        rows = list(csv_reader)
        assert len(rows) >= 2  # Header + data
        assert 'current_age' in rows[0][0].lower() or len(rows[0]) > 5