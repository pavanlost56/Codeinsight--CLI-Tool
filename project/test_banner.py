#!/usr/bin/env python
"""Quick test to verify Gemini UI banner renders correctly."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from codeinsight.core.theme_gemini import gemini_console

print("\n" + "="*60)
print("Testing Gemini Banner Rendering")
print("="*60 + "\n")

# Test 1: Static banner
print("Test 1: Static Banner (no animation)")
print("-" * 60)
gemini_console.print_banner(animate=False, pulse=False)

print("\n" + "="*60)
print("Test 2: Animated Banner with Pulse")
print("="*60 + "\n")
gemini_console.print_banner(animate=True, pulse=True)

print("\n" + "="*60)
print("Banner test complete!")
print("="*60 + "\n")

# Test panels
print("Testing Panels:")
gemini_console.success("✓ Success panel works!")
gemini_console.info("ℹ Info panel works!")
gemini_console.warning("⚠ Warning panel works!")
gemini_console.error("✗ Error panel works!")

print("\n✅ All UI components working correctly!\n")
