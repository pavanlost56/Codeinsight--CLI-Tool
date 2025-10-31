#!/usr/bin/env python
"""
Demo script to showcase the Gemini UI features of CodeInsight.
Run this to see all the animated effects, panels, and styling.
"""

import sys
import time
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

from codeinsight.core.theme_gemini import gemini_console

def demo_banner():
    """Demo: Animated banner with pulse effect"""
    print("\n" + "="*60)
    print("DEMO 1: Animated Banner with Pulse Effect")
    print("="*60)
    gemini_console.print_banner(animate=True, pulse=True)
    time.sleep(1)

def demo_messages():
    """Demo: Different message types"""
    print("\n" + "="*60)
    print("DEMO 2: Message Panels (Success, Warning, Error, Info)")
    print("="*60)
    
    gemini_console.success("✓ Documentation updated successfully!")
    time.sleep(0.5)
    
    gemini_console.warning("⚠ Ollama service is not running. Some features may be limited.")
    time.sleep(0.5)
    
    gemini_console.error("✗ Failed to connect to database. Please check your configuration.")
    time.sleep(0.5)
    
    gemini_console.info("ℹ Using cached embeddings for faster responses.")
    time.sleep(1)

def demo_code_block():
    """Demo: Code block with syntax highlighting"""
    print("\n" + "="*60)
    print("DEMO 3: Code Block with Syntax Highlighting")
    print("="*60)
    
    code_sample = '''def fibonacci(n: int) -> int:
    """Calculate the nth Fibonacci number."""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Usage
result = fibonacci(10)
print(f"Fibonacci(10) = {result}")'''
    
    gemini_console.code_block(code_sample, "python")
    time.sleep(1)

def demo_section():
    """Demo: Section panels"""
    print("\n" + "="*60)
    print("DEMO 4: Section Panels with Gradient Borders")
    print("="*60)
    
    gemini_console.section(
        "[bold bright_cyan]Query Results[/bold bright_cyan]",
        "Found 15 relevant documentation chunks for 'React hooks'.\n\n"
        "Top matches:\n"
        "  • useState - Managing component state\n"
        "  • useEffect - Side effects and lifecycle\n"
        "  • useContext - Consuming context values"
    )
    time.sleep(1)

def demo_progress():
    """Demo: Progress bar with animations"""
    print("\n" + "="*60)
    print("DEMO 5: Animated Progress Bar")
    print("="*60)
    
    with gemini_console.progress(total=100) as progress:
        task = progress.add_task("[bright_cyan]Indexing documentation...", total=100)
        for i in range(0, 100, 10):
            time.sleep(0.2)
            progress.update(task, advance=10)
    
    gemini_console.success("Indexing complete!")
    time.sleep(1)

def demo_prompt():
    """Demo: Simple prompt (non-blocking)"""
    print("\n" + "="*60)
    print("DEMO 6: Styled Input Prompt")
    print("="*60)
    
    gemini_console.info("Simple prompt demo (type 'skip' to skip):", style="bright_cyan")
    # Note: prompt_dynamic would be interactive, so we skip in demo mode
    gemini_console.console.print("[dim]  › [/dim][bright_cyan]What would you like to know?[/bright_cyan] [dim]▌[/dim]")
    gemini_console.console.print("[dim]    (In interactive mode, this would show animated cursor and suggestions)[/dim]")
    time.sleep(1)

def demo_streaming_output():
    """Demo: Simulated streaming LLM output"""
    print("\n" + "="*60)
    print("DEMO 7: Simulated Streaming Output")
    print("="*60)
    
    gemini_console.section(
        "[magenta]CodeInsight Assistant[/magenta]",
        "Generating response..."
    )
    
    response_text = """React Hooks are functions that let you use state and other React features without writing a class.

Key hooks include:
• useState - For managing local component state
• useEffect - For side effects and lifecycle
• useContext - For consuming React context

Example usage:
```python
const [count, setCount] = useState(0);
```

This makes functional components much more powerful!"""
    
    # Simulate streaming by showing text incrementally
    from rich.live import Live
    from rich.panel import Panel
    from rich.text import Text
    
    lines = response_text.split('\n')
    with Live(console=gemini_console.console, refresh_per_second=10) as live:
        accumulated = ""
        for line in lines:
            accumulated += line + "\n"
            panel = Panel(
                Text(accumulated.strip()),
                title="[magenta]CodeInsight Response[/magenta]",
                border_style="cyan",
                padding=(1, 2)
            )
            live.update(panel)
            time.sleep(0.3)
    
    time.sleep(1)

def main():
    """Run all demos"""
    gemini_console.console.clear()
    
    gemini_console.console.print("\n[bold bright_cyan]╔═══════════════════════════════════════════════╗[/bold bright_cyan]")
    gemini_console.console.print("[bold bright_cyan]║[/bold bright_cyan]  [bold magenta]CodeInsight Gemini UI Demo[/bold magenta]           [bold bright_cyan]║[/bold bright_cyan]")
    gemini_console.console.print("[bold bright_cyan]╚═══════════════════════════════════════════════╝[/bold bright_cyan]\n")
    
    demos = [
        demo_banner,
        demo_messages,
        demo_code_block,
        demo_section,
        demo_progress,
        demo_prompt,
        demo_streaming_output,
    ]
    
    for i, demo in enumerate(demos, 1):
        try:
            demo()
        except KeyboardInterrupt:
            gemini_console.warning("\nDemo interrupted by user.")
            break
        except Exception as e:
            gemini_console.error(f"Demo {i} failed: {e}")
    
    print("\n" + "="*60)
    gemini_console.success("✨ Demo complete! All Gemini UI features showcased.")
    gemini_console.info("\nRun [bright_cyan]'codeinsight -i'[/bright_cyan] to try the interactive mode!")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
