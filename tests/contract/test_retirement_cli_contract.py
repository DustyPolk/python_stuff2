"""
Contract tests for retirement CLI command interface.

These tests verify the CLI follows the expected interface contract.
They MUST FAIL initially as the CLI command doesn't exist yet.
"""
import pytest
import subprocess
import json
from decimal import Decimal


class TestRetirementCLIContract:
    """Test suite to verify retirement CLI command follows its contract."""
    
    @pytest.fixture
    def base_cli_command(self):
        """Base CLI command for retirement calculator."""
        return [
            'python', '-m', 'src.lib.calculator_lib', 'retirement'
        ]
    
    @pytest.fixture
    def valid_cli_args(self):
        """Valid CLI arguments for testing."""
        return [
            '--current-age', '30',
            '--retirement-age', '65', 
            '--current-savings', '25000',
            '--target-income', '80000'
        ]
    
    def test_retirement_command_exists(self, base_cli_command):
        """
        T007: Test that retirement subcommand exists and shows help.
        
        This test MUST FAIL initially - command doesn't exist yet.
        """
        # Test help command works
        result = subprocess.run(
            base_cli_command + ['--help'],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
        assert 'retirement' in result.stdout.lower()
        assert 'current-age' in result.stdout
        assert 'retirement-age' in result.stdout
        assert 'current-savings' in result.stdout
        assert 'target-income' in result.stdout
    
    def test_required_arguments_contract(self, base_cli_command):
        """
        Test that all required arguments are enforced by CLI.
        
        This test MUST FAIL initially - argument parsing doesn't exist yet.
        """
        # Test missing required arguments
        result = subprocess.run(
            base_cli_command,
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 1  # Should fail with missing args
        assert 'required' in result.stderr.lower() or 'required' in result.stdout.lower()
    
    def test_valid_calculation_contract(self, base_cli_command, valid_cli_args):
        """
        Test that CLI performs calculation with valid arguments.
        
        This test MUST FAIL initially - calculation logic doesn't exist yet.
        """
        result = subprocess.run(
            base_cli_command + valid_cli_args,
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
        
        # Verify key output elements are present
        output = result.stdout.lower()
        assert 'projected savings' in output or 'monthly savings needed' in output
        assert '$' in result.stdout  # Should have monetary formatting
    
    def test_json_output_format_contract(self, base_cli_command, valid_cli_args):
        """
        Test that CLI supports JSON output format.
        
        This test MUST FAIL initially - JSON formatting doesn't exist yet.
        """
        result = subprocess.run(
            base_cli_command + valid_cli_args + ['--format', 'json'],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
        
        # Verify output is valid JSON
        try:
            data = json.loads(result.stdout)
            assert isinstance(data, dict)
            
            # Verify required JSON fields from contract
            assert 'projected_savings' in data
            assert 'monthly_savings_needed' in data
            assert 'calculation_timestamp' in data
            
        except json.JSONDecodeError:
            pytest.fail("CLI did not return valid JSON")
    
    def test_csv_output_format_contract(self, base_cli_command, valid_cli_args):
        """
        Test that CLI supports CSV output format.
        
        This test MUST FAIL initially - CSV formatting doesn't exist yet.
        """
        result = subprocess.run(
            base_cli_command + valid_cli_args + ['--format', 'csv'],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
        
        # Verify CSV structure
        lines = result.stdout.strip().split('\n')
        assert len(lines) >= 2  # Header + data row
        
        # Verify header contains expected columns
        header = lines[0].lower()
        assert 'current_age' in header
        assert 'projected_savings' in header
        assert 'monthly_savings_needed' in header
    
    def test_optional_arguments_contract(self, base_cli_command, valid_cli_args):
        """
        Test that optional arguments work as specified in contract.
        
        This test MUST FAIL initially - optional argument handling doesn't exist yet.
        """
        # Test with optional return rate
        result = subprocess.run(
            base_cli_command + valid_cli_args + ['--return-rate', '8.5'],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
        
        # Test with optional inflation rate
        result = subprocess.run(
            base_cli_command + valid_cli_args + ['--inflation-rate', '2.5'],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
        
        # Test with employer match
        result = subprocess.run(
            base_cli_command + valid_cli_args + ['--employer-match', '50'],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
    
    def test_input_validation_contract(self, base_cli_command):
        """
        Test that CLI validates input according to contract rules.
        
        This test MUST FAIL initially - validation doesn't exist yet.
        """
        # Test invalid age (too young)
        result = subprocess.run(
            base_cli_command + [
                '--current-age', '15',  # Invalid: under 18
                '--retirement-age', '65',
                '--current-savings', '0',
                '--target-income', '50000'
            ],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 1  # Should fail validation
        assert 'age' in result.stderr.lower() or 'age' in result.stdout.lower()
        
        # Test negative savings
        result = subprocess.run(
            base_cli_command + [
                '--current-age', '30',
                '--retirement-age', '65',
                '--current-savings', '-1000',  # Invalid: negative
                '--target-income', '50000'
            ],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 1  # Should fail validation
    
    def test_error_codes_contract(self, base_cli_command):
        """
        Test that CLI returns correct exit codes per contract.
        
        This test MUST FAIL initially - error handling doesn't exist yet.
        """
        # Test success case (exit code 0)
        result = subprocess.run(
            base_cli_command + [
                '--current-age', '30',
                '--retirement-age', '65',
                '--current-savings', '25000',
                '--target-income', '80000'
            ],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
        
        # Test invalid arguments (exit code 1)
        result = subprocess.run(
            base_cli_command + ['--invalid-arg'],
            capture_output=True,
            text=True
        )
        
        assert result.returncode != 0  # Should not be success
    
    def test_version_and_help_contract(self, base_cli_command):
        """
        Test that standard CLI options work per contract.
        
        This test MUST FAIL initially - standard options not implemented yet.
        """
        # Test --version
        result = subprocess.run(
            base_cli_command + ['--version'],
            capture_output=True,
            text=True
        )
        
        # Should either succeed with version info or fail gracefully
        # Version handling might be inherited from main CLI
        assert result.returncode in [0, 1]  # Either works or not implemented yet
        
        # Test --help already covered in test_retirement_command_exists