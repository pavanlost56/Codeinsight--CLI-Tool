#!/usr/bin/env python3
"""
CodeInsight CLI Launcher
Usage: python codeinsight.py [options] [query]
"""

import sys
import os

# Add the project directory to Python path
project_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_dir)

# Import and run the CLI
from codeinsight.cli import cli

if __name__ == "__main__":
    cli()
