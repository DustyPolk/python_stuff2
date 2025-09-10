"""
T037: Create src/main.py for GUI launch with logging setup
T038: Add command-line arguments for debug mode
Main entry point for the GUI application.
"""
import sys
import os
import argparse
import logging
import tkinter as tk
from tkinter import messagebox

# Add src directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.app import CompoundInterestApp


def setup_logging(debug_mode: bool = False):
    """Setup logging configuration."""
    log_level = logging.DEBUG if debug_mode else logging.INFO
    log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    logging.basicConfig(
        level=log_level,
        format=log_format,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('calculator.log', mode='a')
        ]
    )
    
    # Create logger for this application
    logger = logging.getLogger('compound_calculator')
    return logger


def create_argument_parser():
    """Create command line argument parser."""
    parser = argparse.ArgumentParser(
        description='Compound Interest Calculator GUI Application',
        prog='Compound Interest Calculator'
    )
    
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Enable debug mode with verbose logging'
    )
    
    parser.add_argument(
        '--log-level',
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
        default='INFO',
        help='Set logging level (default: INFO)'
    )
    
    return parser


def main():
    """Main application entry point."""
    # Parse command line arguments
    parser = create_argument_parser()
    args = parser.parse_args()
    
    # Setup logging
    debug_mode = args.debug or args.log_level == 'DEBUG'
    logger = setup_logging(debug_mode)
    
    logger.info("Starting Compound Interest Calculator GUI")
    
    try:
        # Create main window
        root = tk.Tk()
        
        # Set application icon (if available)
        try:
            # This would set an icon if we had one
            # root.iconbitmap('calculator.ico')
            pass
        except:
            pass
        
        # Handle window closing
        def on_closing():
            logger.info("Application closing")
            root.destroy()
        
        root.protocol("WM_DELETE_WINDOW", on_closing)
        
        # Create application
        app = CompoundInterestApp(root)
        
        logger.info("GUI initialized successfully")
        
        if debug_mode:
            logger.debug("Debug mode enabled")
            logger.debug(f"Tkinter version: {tk.TkVersion}")
            logger.debug(f"Python version: {sys.version}")
        
        # Start main event loop
        logger.info("Starting GUI event loop")
        root.mainloop()
        
        logger.info("Application terminated normally")
        
    except KeyboardInterrupt:
        logger.info("Application interrupted by user")
        sys.exit(0)
        
    except Exception as e:
        error_msg = f"Fatal error starting application: {str(e)}"
        logger.error(error_msg, exc_info=True)
        
        # Show error dialog if possible
        try:
            root = tk.Tk()
            root.withdraw()  # Hide main window
            messagebox.showerror("Application Error", error_msg)
            root.destroy()
        except:
            pass
        
        sys.exit(1)


if __name__ == '__main__':
    main()