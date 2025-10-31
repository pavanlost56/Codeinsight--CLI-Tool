#!/usr/bin/env python3
"""
CodeInsight CLI Demo Script
Demonstrates the enhanced Gemini CLI-style features
"""

import sys
import os
import time

# Add the project directory to Python path
project_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_dir)

from codeinsight.core.theme_gemini import gemini_console

def demo_banner():
    """Demo the animated banner."""
    print("🎨 Demo: Animated Banner")
    print("=" * 50)
    gemini_console.print_banner(animate=True, pulse=True)
    time.sleep(1)

def demo_prompts():
    """Demo the enhanced prompts."""
    print("\n💬 Demo: Enhanced Prompts")
    print("=" * 50)
    
    # Demo static prompt
    print("Static prompt:")
    user_input = gemini_console.prompt("❯ You › ")
    print(f"User entered: {user_input}")
    
    # Demo dynamic prompt (simplified)
    print("\nDynamic prompt with suggestions:")
    print("(This would show animated cursor and suggestions)")

def demo_components():
    """Demo UI components."""
    print("\n🎯 Demo: UI Components")
    print("=" * 50)
    
    # Success message
    gemini_console.success("✓ Feature implemented successfully!")
    
    # Warning message
    gemini_console.warning("⚠ This is a demo warning")
    
    # Info section
    gemini_console.section("Demo Section", "This is a demo section with enhanced styling")
    
    # Code block
    gemini_console.code_block("def hello_world():\n    print('Hello, CodeInsight!')\n    return 'success'", "python")

def demo_progress():
    """Demo progress indicators."""
    print("\n⏳ Demo: Progress Indicators")
    print("=" * 50)
    
    with gemini_console.progress(total=100) as progress:
        task = progress.add_task("Processing demo...", total=100)
        for i in range(0, 100, 10):
            time.sleep(0.1)
            progress.update(task, advance=10)
    
    print("\nSpinner demo:")
    with gemini_console.spinner_context("Loading demo features..."):
        time.sleep(2)

def main():
    """Run the complete demo."""
    print("🚀 CodeInsight CLI Demo")
    print("Enhanced Gemini CLI-style features demonstration")
    print("=" * 60)
    
    try:
        demo_banner()
        demo_prompts()
        demo_components()
        demo_progress()
        
        print("\n✨ Demo Complete!")
        print("=" * 60)
        print("🎉 All features working perfectly!")
        print("💡 Try running 'python codeinsight.py' for the full experience")
        
    except KeyboardInterrupt:
        print("\n\n👋 Demo interrupted. Thanks for watching!")
    except Exception as e:
        print(f"\n❌ Demo error: {e}")

if __name__ == "__main__":
    main()
