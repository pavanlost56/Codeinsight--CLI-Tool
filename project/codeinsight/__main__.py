#!/usr/bin/env python3
"""
CodeInsight v2.0 - Unified Chat CLI Entry Point
Launches Gemini-style interactive chat by default.
"""

import sys
import os

# Add the project directory to Python path
project_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_dir)

# Import and run the new unified CLI
from codeinsight.cli_v2 import main

if __name__ == "__main__":
    main()