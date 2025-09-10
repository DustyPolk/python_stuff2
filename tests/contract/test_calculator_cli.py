"""
T005: Contract test for calculate command
This test defines the expected behavior of the CLI calculate command.
MUST FAIL until implementation is complete.
"""
import subprocess
import json
import pytest


def test_calculate_command_with_valid_inputs():
    """Test calculate command with valid parameters returns expected output format."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "calculate",
        "--principal", "1000.00",
        "--rate", "5.0", 
        "--frequency", "monthly",
        "--years", "10",
        "--format", "json"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    output = json.loads(result.stdout)
    
    # Expected contract behavior
    assert "final_amount" in output
    assert "interest_earned" in output
    assert "effective_rate" in output
    assert "parameters" in output
    
    # Validate calculation correctness (approximately)
    assert abs(output["final_amount"] - 1647.01) < 0.1
    assert abs(output["interest_earned"] - 647.01) < 0.1
    assert abs(output["effective_rate"] - 5.116) < 0.01


def test_calculate_command_human_format():
    """Test calculate command with human-readable output format."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "calculate", 
        "--principal", "5000",
        "--rate", "3.5",
        "--frequency", "quarterly", 
        "--years", "5",
        "--format", "human"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    assert "Compound Interest Calculation Results" in result.stdout
    assert "Principal Amount: $5,000.00" in result.stdout
    assert "Annual Rate: 3.5%" in result.stdout
    assert "Final Amount:" in result.stdout
    assert "Interest Earned:" in result.stdout


def test_calculate_command_csv_format():
    """Test calculate command with CSV output format."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "calculate",
        "--principal", "2000", 
        "--rate", "4.5",
        "--frequency", "annually",
        "--years", "3",
        "--format", "csv"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    lines = result.stdout.strip().split('\n')
    assert len(lines) == 2  # Header + data
    assert "principal,rate,frequency,years,final_amount,interest_earned,effective_rate" in lines[0]


def test_calculate_command_invalid_principal():
    """Test calculate command rejects invalid principal amount."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "calculate",
        "--principal", "-1000",  # Invalid: negative
        "--rate", "5.0",
        "--frequency", "monthly", 
        "--years", "10"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 1  # INVALID_PRINCIPAL error code
    assert "Principal amount must be positive" in result.stderr


def test_calculate_command_invalid_rate():
    """Test calculate command rejects invalid interest rate.""" 
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "calculate",
        "--principal", "1000",
        "--rate", "150",  # Invalid: > 100%
        "--frequency", "monthly",
        "--years", "10"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 1  # INVALID_RATE error code
    assert "Interest rate must be between 0% and 100%" in result.stderr


def test_calculate_command_invalid_frequency():
    """Test calculate command rejects invalid frequency."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "calculate",
        "--principal", "1000", 
        "--rate", "5.0",
        "--frequency", "invalid_freq",
        "--years", "10"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 1  # INVALID_FREQUENCY error code
    assert "Invalid compounding frequency" in result.stderr


def test_calculate_command_invalid_period():
    """Test calculate command rejects invalid time period."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "calculate",
        "--principal", "1000",
        "--rate", "5.0", 
        "--frequency", "monthly",
        "--years", "150"  # Invalid: > 100 years
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 1  # INVALID_PERIOD error code  
    assert "Time period must be between 0 and 100 years" in result.stderr