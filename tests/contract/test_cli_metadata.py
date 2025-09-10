"""
T007: Contract test for --version and --help
This test defines the expected behavior of CLI metadata commands.
MUST FAIL until implementation is complete.
"""
import subprocess
import pytest


def test_version_command():
    """Test --version returns correct version information."""
    cmd = ["python", "-m", "src.lib.calculator_lib", "--version"]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    assert "compound-interest-calculator version 1.0.0" in result.stdout


def test_help_command():
    """Test --help returns usage information."""
    cmd = ["python", "-m", "src.lib.calculator_lib", "--help"]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    assert "usage:" in result.stdout.lower() or "Usage:" in result.stdout
    assert "calculate" in result.stdout
    assert "validate" in result.stdout
    assert "--principal" in result.stdout
    assert "--rate" in result.stdout
    assert "--frequency" in result.stdout
    assert "--years" in result.stdout


def test_calculate_help():
    """Test calculate command help."""
    cmd = ["python", "-m", "src.lib.calculator_lib", "calculate", "--help"]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    assert "calculate" in result.stdout.lower()
    assert "principal" in result.stdout.lower()
    assert "rate" in result.stdout.lower()  
    assert "frequency" in result.stdout.lower()
    assert "years" in result.stdout.lower()
    assert "format" in result.stdout.lower()


def test_validate_help():
    """Test validate command help."""
    cmd = ["python", "-m", "src.lib.calculator_lib", "validate", "--help"]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode == 0
    assert "validate" in result.stdout.lower()
    assert "principal" in result.stdout.lower()
    assert "rate" in result.stdout.lower()
    assert "frequency" in result.stdout.lower()
    assert "years" in result.stdout.lower()


def test_no_command_shows_help():
    """Test running with no command shows help."""
    cmd = ["python", "-m", "src.lib.calculator_lib"]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    # Should show help and exit with error (no command provided)
    assert result.returncode != 0
    assert "usage:" in result.stderr.lower() or "Usage:" in result.stderr or "usage:" in result.stdout.lower()


def test_invalid_command():
    """Test invalid command shows error and help."""
    cmd = ["python", "-m", "src.lib.calculator_lib", "invalid_command"]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    assert result.returncode != 0
    # Should indicate invalid command
    assert len(result.stderr) > 0 or len(result.stdout) > 0