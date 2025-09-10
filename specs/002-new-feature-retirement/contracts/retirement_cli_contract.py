"""
Contract specification for Retirement Calculator CLI

This contract defines the expected command-line interface behavior
for the retirement planning calculator.
"""
from typing import Dict, List, Any
from dataclasses import dataclass

@dataclass 
class CLICommandContract:
    """Contract for the retirement CLI command"""
    
    # Command definition
    command_name: str = "retirement"
    parent_command: str = "calculator_lib"
    help_description: str = "Calculate retirement planning projections and savings requirements"
    
    # Required arguments
    required_arguments = {
        '--current-age': {
            'type': float,
            'help': 'Your current age in years',
            'validation': 'range(18, 100)',
            'example': 30
        },
        '--retirement-age': {
            'type': float, 
            'help': 'Target retirement age in years',
            'validation': 'greater_than(current_age) and range(current_age, 100)',
            'example': 65
        },
        '--current-savings': {
            'type': float,
            'help': 'Current retirement savings balance',
            'validation': 'non_negative',
            'example': 25000
        },
        '--target-income': {
            'type': float,
            'help': 'Desired annual income in retirement',
            'validation': 'positive',
            'example': 80000
        }
    }
    
    # Optional arguments
    optional_arguments = {
        '--return-rate': {
            'type': float,
            'default': 7.0,
            'help': 'Expected annual return rate (percentage)',
            'validation': 'range(0, 50)',
            'example': 7.5
        },
        '--inflation-rate': {
            'type': float,
            'default': 3.0,
            'help': 'Expected annual inflation rate (percentage)',
            'validation': 'range(0, 20)',
            'example': 2.5
        },
        '--employer-match': {
            'type': float,
            'default': 0.0,
            'help': 'Employer 401k match rate (percentage)',
            'validation': 'range(0, 100)',
            'example': 50.0
        },
        '--employer-match-limit': {
            'type': float,
            'default': 0.0,
            'help': 'Maximum annual employer match amount',
            'validation': 'non_negative',
            'example': 5000
        },
        '--social-security': {
            'type': bool,
            'default': True,
            'help': 'Include Social Security benefits estimate',
            'flag': True
        },
        '--format': {
            'type': str,
            'default': 'text',
            'choices': ['text', 'json', 'csv'],
            'help': 'Output format'
        }
    }
    
    # Standard CLI arguments (inherited)
    standard_arguments = {
        '--help': 'Show help message and exit',
        '--version': 'Show version information and exit',
        '--verbose': 'Enable verbose output'
    }

@dataclass
class CLIOutputContract:
    """Contract for CLI output formats and content"""
    
    # Text format output structure
    text_format_structure = {
        'header': 'Retirement Planning Calculation',
        'separator': '=' * 40,
        'input_summary': [
            'Current age: {current_age} years',
            'Retirement age: {retirement_age} years', 
            'Years to retirement: {years_to_retirement}',
            'Current savings: ${current_savings:,.2f}',
            'Target annual income: ${target_income:,.2f}',
            'Expected return rate: {return_rate:.1f}%',
            'Inflation rate: {inflation_rate:.1f}%'
        ],
        'results_section': [
            'Projected savings at retirement: ${projected_savings:,.2f}',
            'Monthly savings needed: ${monthly_savings_needed:,.2f}',
            'Total contributions needed: ${total_contributions:,.2f}',
            'Total employer match: ${employer_match:,.2f}',
            'Inflation-adjusted target: ${inflation_adjusted_target:,.2f}',
            'Retirement gap/surplus: ${retirement_gap:,.2f}'
        ],
        'social_security_section': [
            'Estimated monthly Social Security: ${ss_monthly:,.2f}',
            'Annual Social Security: ${ss_annual:,.2f}'
        ],
        'summary_section': [
            'Retirement coverage: {coverage_years:.1f} years',
            'Gap percentage: {gap_percentage:.1f}%',
            'Recommendation: {recommendation}'
        ]
    }
    
    # JSON format structure
    json_format_structure = {
        'calculation_timestamp': 'ISO datetime string',
        'input_parameters': {
            'current_age': 'decimal',
            'retirement_age': 'decimal',
            'current_savings': 'decimal',
            'target_annual_income': 'decimal',
            'expected_return_rate': 'decimal',
            'inflation_rate': 'decimal'
        },
        'results': {
            'projected_savings': 'decimal',
            'monthly_savings_needed': 'decimal', 
            'total_contributions': 'decimal',
            'total_employer_match': 'decimal',
            'inflation_adjusted_target': 'decimal',
            'retirement_gap': 'decimal',
            'social_security_benefit': 'decimal'
        },
        'analysis': {
            'gap_percentage': 'decimal',
            'years_of_coverage': 'decimal',
            'replacement_ratio': 'decimal',
            'recommendation': 'string'
        }
    }
    
    # CSV format column headers
    csv_format_columns = [
        'calculation_date',
        'current_age',
        'retirement_age', 
        'years_to_retirement',
        'current_savings',
        'target_income',
        'return_rate',
        'inflation_rate',
        'projected_savings',
        'monthly_savings_needed',
        'total_contributions',
        'employer_match',
        'inflation_adjusted_target', 
        'retirement_gap',
        'social_security_monthly',
        'gap_percentage',
        'years_coverage'
    ]

@dataclass
class CLIErrorContract:
    """Contract for CLI error handling and messages"""
    
    # Exit codes
    exit_codes = {
        'SUCCESS': 0,
        'INVALID_ARGUMENTS': 1,
        'CALCULATION_ERROR': 2,
        'FILE_IO_ERROR': 3,
        'SYSTEM_ERROR': 4
    }
    
    # Error message formats
    error_messages = {
        'invalid_age': 'Error: Age must be between 18 and 100 years',
        'invalid_retirement_age': 'Error: Retirement age must be greater than current age',
        'negative_savings': 'Error: Current savings cannot be negative',
        'invalid_income': 'Error: Target income must be positive',
        'invalid_rate': 'Error: {rate_type} must be between 0% and {max_rate}%',
        'calculation_overflow': 'Error: Calculation result too large for precision',
        'impossible_target': 'Error: Target cannot be achieved with given parameters',
        'missing_required': 'Error: Missing required argument: {argument}',
        'invalid_format': 'Error: Invalid output format. Use: text, json, or csv'
    }
    
    # Error context information
    error_context_fields = [
        'timestamp',
        'command_arguments',
        'error_type',
        'error_details',
        'suggested_fix'
    ]

@dataclass  
class CLIUsageContract:
    """Contract for CLI usage examples and help content"""
    
    # Usage examples
    usage_examples = [
        {
            'description': 'Basic retirement calculation',
            'command': 'python -m calculator_lib retirement --current-age 30 --retirement-age 65 --current-savings 25000 --target-income 80000'
        },
        {
            'description': 'With custom return and inflation rates', 
            'command': 'python -m calculator_lib retirement --current-age 35 --retirement-age 62 --current-savings 100000 --target-income 120000 --return-rate 8.5 --inflation-rate 2.5'
        },
        {
            'description': 'Including employer 401k match',
            'command': 'python -m calculator_lib retirement --current-age 28 --retirement-age 65 --current-savings 15000 --target-income 75000 --employer-match 50 --employer-match-limit 5000'
        },
        {
            'description': 'JSON output for programmatic use',
            'command': 'python -m calculator_lib retirement --current-age 40 --retirement-age 65 --current-savings 200000 --target-income 100000 --format json'
        }
    ]
    
    # Help text structure
    help_structure = {
        'description': 'Calculate retirement savings requirements and projections',
        'usage': 'calculator_lib retirement [OPTIONS]',
        'required_section': 'Required Arguments:',
        'optional_section': 'Optional Arguments:', 
        'examples_section': 'Examples:',
        'footer': 'For more information, visit: [project documentation URL]'
    }

# Integration contract with existing CLI
class CLIIntegrationContract:
    """Contract for integrating retirement command with existing CLI structure"""
    
    # Must follow existing patterns
    integration_requirements = {
        'subcommand_registration': 'Add to main parser subcommands',
        'argument_parsing': 'Use existing argument parsing patterns',
        'error_handling': 'Consistent with existing error handling',
        'output_formatting': 'Follow existing format conventions',
        'logging': 'Use existing logging configuration',
        'testing': 'Follow existing CLI test patterns'
    }
    
    # Shared utilities to use
    shared_utilities = [
        'format_currency_output',
        'handle_decimal_precision', 
        'validate_numeric_input',
        'format_error_messages',
        'setup_logging',
        'parse_common_arguments'
    ]
    
    # Consistency requirements
    consistency_requirements = {
        'command_naming': 'Follow existing kebab-case convention',
        'argument_naming': 'Use existing argument name patterns',
        'help_formatting': 'Match existing help text style',
        'version_info': 'Include in --version output',
        'error_codes': 'Use consistent exit code meanings'
    }