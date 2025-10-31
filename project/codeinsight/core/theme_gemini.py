"""
Gemini theme for CodeInsight CLI using Rich styling components.
Provides a futuristic, neon-styled interface with animated elements.

This module exposes `gemini_console`, a lightweight wrapper around
Rich's Console that provides an animated banner, an enhanced prompt
with a breathing cursor and suggestion footer, and helpers for
rendering gradient panels. It purposely avoids adding new external
dependencies so it can run in a local environment.
"""

from rich.console import Console, RenderableType
from rich.theme import Theme
from rich.style import Style
from rich.padding import Padding
from rich.panel import Panel
from rich.text import Text
from rich.live import Live
from rich.layout import Layout
from rich.spinner import Spinner
from typing import Optional, Any, Callable, List
import time
import threading

# Gemini theme color palette - matching official Gemini CLI colors
GEMINI_THEME = Theme({
    "banner": "bold #89B4FA",  # AccentBlue from Gemini CLI
    "accent": "#CBA6F7",      # AccentPurple from Gemini CLI  
    "prompt": "bright_cyan",
    "info": "bright_white",
    "success": "#A6E3A1",     # AccentGreen from Gemini CLI
    "warning": "#F9E2AF",    # AccentYellow from Gemini CLI
    "error": "#F38BA8",      # AccentRed from Gemini CLI
    "highlight": "#89DCEB",  # AccentCyan from Gemini CLI
    "dim": "#6C7086",       # Gray from Gemini CLI
    "border": "#89DCEB",    # AccentCyan for borders
    "gradient_1": "#4796E4", # Gradient colors from Gemini CLI
    "gradient_2": "#847ACE",
    "gradient_3": "#C3677F",
})

# CodeInsight ASCII Art (Windows-compatible)
CODEINSIGHT_BANNER_LONG = [
    "  _____           _ _       _   _     _       _   _   _   _   _   _   _   _ ",
    " / ____|         | (_)     | | | |   (_)     | | | | | | | | | | | | | | | |",
    "| |     ___   ___| |_ _ __ | |_| |__  _ _ __ | |_| |_| |_| |_| |_| |_| |_| |_|",
    "| |    / _ \\ / __| | | '_ \\| __| '_ \\| | '_ \\| __| __| __| __| __| __| __| __|",
    "| |___| (_) | (__| | | | | | |_| | | | | | | | |_| |_| |_| |_| |_| |_| |_| |_|",
    " \\_____\\___/ \\___|_|_|_| |_|\\__|_| |_|_|_| |_|\\__|\\__|\\__|\\__|\\__|\\__|\\__|\\__|",
]

CODEINSIGHT_BANNER_SHORT = [
    "  _____           _ _       _   _     _       _   _   _   _   _   _   _   _ ",
    " / ____|         | (_)     | | | |   (_)     | | | | | | | | | | | | | | | |",
    "| |     ___   ___| |_ _ __ | |_| |__  _ _ __ | |_| |_| |_| |_| |_| |_| |_| |_|",
    "| |    / _ \\ / __| | | '_ \\| __| '_ \\| | '_ \\| __| __| __| __| __| __| __| __|",
    "| |___| (_) | (__| | | | | | |_| | | | | | | | |_| |_| |_| |_| |_| |_| |_| |_|",
    " \\_____\\___/ \\___|_|_|_| |_|\\__|_| |_|_|_| |_|\\__|\\__|\\__|\\__|\\__|\\__|\\__|\\__|",
]

CODEINSIGHT_BANNER_TINY = [
    "  _____           _ _       _   _     _       _   _   _   _   _   _   _   _ ",
    " / ____|         | (_)     | | | |   (_)     | | | | | | | | | | | | | | | |",
    "| |     ___   ___| |_ _ __ | |_| |__  _ _ __ | |_| |_| |_| |_| |_| |_| |_| |_|",
    "| |    / _ \\ / __| | | '_ \\| __| '_ \\| | '_ \\| __| __| __| __| __| __| __| __|",
    "| |___| (_) | (__| | | | | | |_| | | | | | | | |_| |_| |_| |_| |_| |_| |_| |_|",
    " \\_____\\___/ \\___|_|_|_| |_|\\__|_| |_|_|_| |_|\\__|\\__|\\__|\\__|\\__|\\__|\\__|\\__|",
]


class GeminiConsole:
    """Rich console with Gemini theme and advanced UI components.

    Features implemented here are intentionally self-contained and
    designed to work without extra runtime deps. The dynamic prompt
    uses a non-blocking animation while deferring to Python's built-in
    input() for text capture to remain portable.
    """

    def __init__(self):
        self.console = Console(theme=GEMINI_THEME)
        self._spinner = Spinner("dots2", style="bright_cyan")
        # Hook that can be set to provide inline suggestions (callable -> list[str])
        self.suggestion_provider: Optional[Callable[[str], List[str]]] = None

    # --- Banner & animations ---
    def print_banner(self, animate: bool = False, pulse: bool = False):
        """Print the CodeInsight banner with responsive sizing like official Gemini CLI.

        Chooses banner size based on terminal width, with gradient coloring.
        Disabled animations for Windows compatibility.
        """
        # Get terminal width to choose appropriate banner size
        terminal_width = self.console.size.width
        
        # Choose banner based on terminal width (like Gemini CLI)
        if terminal_width >= 80:
            banner_lines = CODEINSIGHT_BANNER_LONG
            banner_name = "CODEINSIGHT"
        elif terminal_width >= 60:
            banner_lines = CODEINSIGHT_BANNER_SHORT  
            banner_name = "CODEINSIGHT"
        else:
            banner_lines = CODEINSIGHT_BANNER_TINY
            banner_name = "CI"
            
        # Always print static banner for Windows compatibility
        self._print_gradient_banner(banner_lines, banner_name)
    
    def _print_gradient_banner(self, banner_lines, banner_name):
        """Print banner with gradient colors matching Gemini CLI."""
        from rich.align import Align
        
        self.console.print()
        
        # Create gradient effect using the official Gemini CLI gradient colors
        gradient_colors = ["#4796E4", "#847ACE", "#C3677F"]
        
        for i, line in enumerate(banner_lines):
            # Cycle through gradient colors
            color_idx = i % len(gradient_colors)
            styled_line = Text(line, style=f"bold {gradient_colors[color_idx]}")
            self.console.print(Align.center(styled_line))
            
        # Add subtitle with brand colors
        subtitle = Text()
        subtitle.append("CodeInsight", style="bold #89B4FA")  # Gemini blue
        subtitle.append(" • ", style="#6C7086")
        subtitle.append("AI Developer Assistant", style="bold #CBA6F7")  # Gemini purple
        subtitle.append(" • ", style="#6C7086")
        subtitle.append("Powered by Local AI", style="bold #A6E3A1")  # Gemini green
        self.console.print(Align.center(subtitle))
        self.console.print()
    
    def _render_animated_banner(self, banner_lines, banner_name, frame_idx, pulse):
        """Render animated banner with pulsing gradient effect."""
        from rich.align import Align
        
        # Build the banner content as a list of renderables
        content_lines = []
        gradient_colors = ["#4796E4", "#847ACE", "#C3677F"]
        
        for i, line in enumerate(banner_lines):
            # Animate gradient by shifting colors based on frame
            if pulse:
                color_idx = (i + frame_idx) % len(gradient_colors)
            else:
                color_idx = i % len(gradient_colors)
            
            styled_line = Text(line, style=f"bold {gradient_colors[color_idx]}")
            content_lines.append(Align.center(styled_line))
        
        # Add animated subtitle with cycling colors
        subtitle = Text()
        color_cycle = ["#89B4FA", "#CBA6F7", "#A6E3A1", "#F9E2AF"]
        primary_color = color_cycle[frame_idx % len(color_cycle)]
        secondary_color = color_cycle[(frame_idx + 1) % len(color_cycle)]
        
        subtitle.append("CodeInsight", style=f"bold {primary_color}")
        subtitle.append(" • ", style="#6C7086")
        subtitle.append("AI Developer Assistant", style=f"bold {secondary_color}")
        subtitle.append(" • ", style="#6C7086")
        subtitle.append("Powered by Local AI", style=f"bold {color_cycle[(frame_idx + 2) % len(color_cycle)]}")
        
        content_lines.append(Text(""))  # Empty line
        content_lines.append(Align.center(subtitle))
        
        # Return as a Layout or Group for proper rendering
        from rich.console import Group
        return Group(*content_lines)

    # --- Prompt & input ---
    def prompt(self, message: str, password: bool = False) -> str:
        """Simple wrapper around input() that applies Rich styling to the message.

        This keeps compatibility with existing code that expects a blocking
        prompt. For a richer interactive experience use `prompt_dynamic`.
        """
        prompt_text = Text(message, style="prompt")
        # Use console.print to style before calling input so terminal escape
        # sequences are rendered properly.
        self.console.print(prompt_text, end="")
        try:
            if password:
                # Fall back to input for password (no masking). Keep simple.
                return input()
            return input()
        except EOFError:
            return ""

    def prompt_dynamic(self, placeholder: str = "", history: Optional[List[str]] = None) -> str:
        """Display a simple Gemini-style input field.

        Simplified for Windows compatibility - no animations.
        """
        placeholder = placeholder or "Ask me anything about your code..."
        
        # Show suggestions if available
        suggestions = []
        if history:
            suggestions = [h for h in reversed(history) if len(h.strip()) > 0][:3]
        
        if suggestions:
            self.console.print()
            self.console.print("[bold #CBA6F7]SUGGESTIONS:[/bold #CBA6F7]")
            for i, suggestion in enumerate(suggestions, 1):
                self.console.print(f"  {i}. [dim]{suggestion}[/dim]")
            self.console.print()
        
        # Simple prompt
        prompt_text = Text()
        prompt_text.append("> ", style="bold #89B4FA")
        prompt_text.append("You", style="bold bright_white")
        prompt_text.append(" > ", style="#6C7086")
        prompt_text.append(placeholder, style="#6C7086 italic")
        
        self.console.print(prompt_text, end="")
        
        try:
            return input()
        except EOFError:
            return ""

    # --- Helpers for panels and progress ---
    def info(self, message: str, style: Optional[str] = None):
        self.console.print(Text(message, style=style or "info"))

    def success(self, message: str):
        panel = Panel(Text(message, style="success"), border_style="cyan", padding=(1, 2), title="SUCCESS")
        self.console.print(panel)

    def warning(self, message: str):
        panel = Panel(Text(message, style="warning"), border_style="magenta", padding=(1, 2), title="WARNING")
        self.console.print(panel)

    def error(self, message: str):
        panel = Panel(Text(message, style="error"), border_style="red", padding=(1, 2), title="ERROR")
        self.console.print(panel)

    def section(self, title: str, content: str):
        panel = Panel(Padding(Text(content), (1, 2)), title=title, border_style="cyan", padding=(0, 1))
        self.console.print(panel)

    def code_block(self, code: str, language: str = ""):
        from rich.syntax import Syntax
        syntax = Syntax(code, language or "text", theme="monokai", line_numbers=False)
        panel = Panel(syntax, border_style="cyan", padding=(1, 2), title=(language or None))
        self.console.print(panel)

    def progress(self, total: int = 100):
        """Create Gemini-style progress bar with gradient colors."""
        from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn, TimeRemainingColumn
        return Progress(
            SpinnerColumn("dots2", style="#89B4FA"),  # Gemini blue spinner
            TextColumn("[progress.description]{task.description}", style="bright_white"),
            BarColumn(
                complete_style="#4796E4",  # Gradient blue for completed
                finished_style="#A6E3A1",  # Gemini green when finished
                bar_width=None
            ),
            TaskProgressColumn(style="#89DCEB"),  # Gemini cyan for percentage
            TimeRemainingColumn(style="#6C7086"),  # Gemini gray for time
            console=self.console
        )
    
    def spinner_context(self, message: str, spinner_style: str = "dots2"):
        """Create a Gemini-style spinner context manager."""
        from rich.spinner import Spinner
        return self.console.status(
            f"[#89B4FA]{message}[/#89B4FA]", 
            spinner=spinner_style,
            spinner_style="#4796E4"
        )
    
    def thinking_spinner(self, message: str = "Thinking"):
        """Create the signature Gemini 'thinking' spinner."""
        return self.spinner_context(f"{message}...", "aesthetic")


# Global console instance
gemini_console = GeminiConsole()
