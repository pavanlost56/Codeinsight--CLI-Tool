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
    def print_banner(self, animate: bool = True, pulse: bool = True):
        """Print or animate the CodeInsight banner with responsive sizing like official Gemini CLI.

        Chooses banner size based on terminal width, with gradient coloring.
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
            
        if not animate:
            # Print static banner with gradient effect
            self._print_gradient_banner(banner_lines, banner_name)
            return

        # Animated version with gradient pulse effect
        self.console.print()
        with Live(refresh_per_second=8, console=self.console, transient=False) as live:
            for i in range(12):  # More frames for smoother animation
                banner_text = self._render_animated_banner(banner_lines, banner_name, i, pulse)
                live.update(Padding(banner_text, (1, 0)))
                time.sleep(0.15)  # Faster animation like Gemini CLI
        self.console.print()
    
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
        """Display an animated, Gemini-style input field with breathing cursor.

        Features matching Gemini CLI:
        - Breathing cursor animation with Gemini colors
        - Contextual suggestions based on history
        - Gradient border effects
        - Responsive placeholder text
        """
        placeholder = placeholder or "Ask me anything about your code..."

        # Enhanced suggestion system like Gemini CLI
        def _get_suggestions(prefix: str) -> List[str]:
            if self.suggestion_provider:
                try:
                    return self.suggestion_provider(prefix)[:3]
                except Exception:
                    return []
            
            # Gemini-style contextual suggestions
            gemini_suggestions = [
                "How do I implement error handling?",
                "Show me best practices for this framework",
                "What are the performance implications?",
                "How can I test this code?",
                "What security considerations should I have?",
                "How do I optimize this for production?"
            ]
            
            if history:
                # Mix history with contextual suggestions
                history_matches = [h for h in reversed(history) if prefix.lower() in h.lower()][:2]
                context_suggestions = [s for s in gemini_suggestions if prefix.lower() in s.lower()][:1]
                return history_matches + context_suggestions
            else:
                return gemini_suggestions[:3]

        # Enhanced animation with Gemini CLI styling
        stop_event = threading.Event()
        captured = {"value": ""}

        def _anim_loop():
            # Gemini-style cursor states with gradient effect
            cursor_states = ["▊", "▋", "▌", "▍", "▎", "▏", " ", "▏", "▎", "▍", "▌", "▋"]
            gradient_states = ["#4796E4", "#847ACE", "#C3677F"]
            idx = 0
            
            while not stop_event.is_set():
                sug = _get_suggestions(captured['value'])
                
                # Create main prompt with gradient cursor
                cursor_color = gradient_states[idx % len(gradient_states)]
                cursor_char = cursor_states[idx % len(cursor_states)]
                
                prompt_content = Text()
                prompt_content.append("❯ ", style="bold #89B4FA")
                prompt_content.append("You", style="bold bright_white")
                prompt_content.append(" › ", style="#6C7086")
                
                if captured.get('value'):
                    prompt_content.append(captured['value'], style="bright_white")
                else:
                    prompt_content.append(placeholder, style="#6C7086 italic")
                
                prompt_content.append(cursor_char, style=f"bold {cursor_color}")
                
                # Create content with suggestions
                content_lines = [prompt_content]
                
                if sug:
                    content_lines.append(Text(""))  # Empty line
                    suggestions_header = Text("💡 Suggestions:", style="#CBA6F7")
                    content_lines.append(suggestions_header)
                    
                    for i, suggestion in enumerate(sug):
                        suggestion_text = Text()
                        suggestion_text.append(f"  {i+1}. ", style="#6C7086")
                        suggestion_text.append(suggestion, style="#89DCEB")
                        content_lines.append(suggestion_text)
                
                # Create panel with gradient border effect
                border_color = gradient_states[(idx // 3) % len(gradient_states)]
                panel = Panel(
                    Padding(Text.assemble(*content_lines), (0, 1)),
                    border_style=border_color,
                    title="[bold #89B4FA]✨ CodeInsight Assistant[/bold #89B4FA]",
                    title_align="left"
                )
                
                live.update(panel)
                idx += 1
                time.sleep(0.15)  # Faster animation like Gemini CLI

        with Live(console=self.console, refresh_per_second=8) as live:
            t = threading.Thread(target=_anim_loop, daemon=True)
            t.start()
            try:
                # Clear any existing content and show the animated prompt
                text = input()
                captured['value'] = text
            except EOFError:
                text = ""
            finally:
                stop_event.set()
                t.join(timeout=0.5)

        return text

    # --- Helpers for panels and progress ---
    def info(self, message: str, style: Optional[str] = None):
        self.console.print(Text(message, style=style or "info"))

    def success(self, message: str):
        panel = Panel(Text(message, style="success"), border_style="cyan", padding=(1, 2), title="✓ Success")
        self.console.print(panel)

    def warning(self, message: str):
        panel = Panel(Text(message, style="warning"), border_style="magenta", padding=(1, 2), title="⚠ Warning")
        self.console.print(panel)

    def error(self, message: str):
        panel = Panel(Text(message, style="error"), border_style="red", padding=(1, 2), title="✗ Error")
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
        return self.spinner_context(f"✨ {message}...", "aesthetic")


# Global console instance
gemini_console = GeminiConsole()


