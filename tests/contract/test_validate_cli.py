"""
T006: Contract test for validate command
This test defines the expected behavior of the CLI validate command.
MUST FAIL until implementation is complete.
"""
import subprocess
import json
import pytest


def test_validate_command_valid_inputs():
    """Test validate command with valid parameters returns success."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "validate",
        "--principal", "1000.00",
        "--rate", "5.0",
        "--frequency", "monthly", 
        "--years", "10"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    output = json.loads(result.stdout)
    
    assert output["valid"] is True
    assert output["errors"] == []


def test_validate_command_multiple_errors():
    """Test validate command with multiple invalid parameters."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "validate",
        "--principal", "-500",  # Invalid: negative
        "--rate", "150",        # Invalid: > 100%
        "--frequency", "monthly",
        "--years", "200"        # Invalid: > 100 years
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0  # Validation doesn't fail, just reports errors
    output = json.loads(result.stdout)
    
    assert output["valid"] is False
    assert len(output["errors"]) >= 2
    
    error_fields = [error["field"] for error in output["errors"]]
    assert "principal" in error_fields
    assert "years" in error_fields


def test_validate_command_edge_case_values():
    """Test validate command with edge case valid values."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "validate",
        "--principal", "0.01",    # Minimum valid
        "--rate", "0",            # Minimum valid  
        "--frequency", "daily",
        "--years", "100"          # Maximum valid
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    output = json.loads(result.stdout)
    
    assert output["valid"] is True
    assert output["errors"] == []


def test_validate_command_decimal_precision():
    """Test validate command handles decimal precision correctly."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "validate",
        "--principal", "1234.56",  # 2 decimal places OK
        "--rate", "5.1234",        # 4 decimal places OK
        "--frequency", "quarterly",
        "--years", "2.5"           # Decimal years OK
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    output = json.loads(result.stdout)
    
    assert output["valid"] is True
    assert output["errors"] == []


def test_validate_command_invalid_frequency():
    """Test validate command with invalid frequency enum value."""
    cmd = [
        "python", "-m", "src.lib.calculator_lib", "validate", 
        "--principal", "1000",
        "--rate", "5.0",
        "--frequency", "biweekly",  # Not in allowed values
        "--years", "10"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    output = json.loads(result.stdout)
    
    assert output["valid"] is False
    assert len(output["errors"]) == 1
    assert output["errors"][0]["field"] == "frequency"
    assert "biweekly" not in ["annually", "semi-annually", "quarterly", "monthly", "daily"]