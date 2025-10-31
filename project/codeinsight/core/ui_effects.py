"""
UI Effects and Animations for CodeInsight v2.1
Beautiful banners, spinners, loading animations, and visual effects.
"""

import time
import sys
from typing import Optional
from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.align import Align
from rich.style import Style
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
import pyfiglet
from contextlib import contextmanager


class UIEffects:
    """Handles all UI animations and visual effects."""
    
    def __init__(self, console: Console, theme: dict):
        self.console = console
        self.theme = theme
        
    def show_banner(self, version: str = "2.1", animate: bool = True):
        """
        Display animated ASCII art banner with theme colors.
        
        Args:
            version: Version string to display
            animate: Whether to animate the startup sequence
        """
        # Clear screen for clean start
        self.console.clear()
        
        # Create ASCII art banner
        fig = pyfiglet.Figlet(font='slant')
        banner_text = fig.renderText('CodeInsight')
        
        # Apply theme gradient
        lines = banner_text.split('\n')
        gradient_text = Text()
        
        for line in lines:
            if line.strip():
                gradient_text.append(line + '\n', style=Style(color=self.theme.get('primary', '#8caaee'), bold=True))
        
        # Center the banner
        self.console.print(Align.center(gradient_text))
        
        # Version and tagline with emoji
        tagline = Text()
        tagline.append(f"🧠 ", style="bold")
        tagline.append(f"v{version}", style=Style(color=self.theme.get('accent', '#a6d189')))
        tagline.append(" — ", style="dim")
        tagline.append("Local-First AI Developer Assistant", style=Style(color=self.theme.get('secondary', '#f4b8e4')))
        
        self.console.print(Align.center(tagline))
        self.console.print()
        
        # Animated startup sequence
        if animate:
            self._startup_animation()
    
    def _startup_animation(self):
        """Animated startup sequence with spinners."""
        steps = [
            ("✨", "Initializing engine", self.theme.get('primary', '#8caaee')),
            ("🌈", "Loading themes", self.theme.get('accent', '#a6d189')),
            ("🔌", "Connecting to Ollama", self.theme.get('secondary', '#f4b8e4')),
            ("⚡", "Ready to assist", self.theme.get('success', '#a6d189')),
        ]
        
        for emoji, message, color in steps:
            spinner_chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
            
            # Animate for ~0.5 seconds
            for i in range(5):
                spinner = spinner_chars[i % len(spinner_chars)]
                self.console.print(
                    f"{emoji} {message} {spinner}",
                    style=Style(color=color),
                    end='\r'
                )
                time.sleep(0.1)
            
            # Show completion
            self.console.print(
                f"{emoji} {message} ✓",
                style=Style(color=color, bold=True)
            )
        
        self.console.print()
        
        # Separator
        separator = "─" * 60
        self.console.print(
            Align.center(Text(separator, style=Style(color=self.theme.get('border', '#626880'))))
        )
        self.console.print()
    
    def show_model_switch_animation(self, model_name: str):
        """Animated model switching with spinner."""
        spinner_chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        
        # Switching animation
        for i in range(8):
            spinner = spinner_chars[i % len(spinner_chars)]
            self.console.print(
                f"🪄 Switching model {spinner}",
                style=Style(color=self.theme.get('primary', '#8caaee')),
                end='\r'
            )
            time.sleep(0.1)
        
        # Success message
        self.console.print(
            f"✅ Model changed → {model_name}",
            style=Style(color=self.theme.get('success', '#a6d189'), bold=True)
        )
    
    def show_theme_switch_animation(self, theme_name: str, emoji: str = "🌌"):
        """Animated theme switching with color transition."""
        spinner_chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        
        # Switching animation
        for i in range(8):
            spinner = spinner_chars[i % len(spinner_chars)]
            self.console.print(
                f"🎨 Changing theme {spinner}",
                style=Style(color=self.theme.get('accent', '#a6d189')),
                end='\r'
            )
            time.sleep(0.1)
        
        # Success message with emoji
        self.console.print(
            f"✅ Theme changed → {theme_name} {emoji}",
            style=Style(color=self.theme.get('success', '#a6d189'), bold=True)
        )
    
    def show_thinking_spinner(self) -> 'ThinkingContext':
        """
        Show animated 'thinking' spinner for LLM responses.
        
        Returns:
            Context manager for the spinner
        """
        return ThinkingContext(self.console, self.theme)
    
    def show_loading_bar(self, task_name: str, total: int = 100) -> Progress:
        """
        Show a progress bar for longer operations.
        
        Args:
            task_name: Name of the task
            total: Total steps
            
        Returns:
            Rich Progress object
        """
        progress = Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=self.console
        )
        progress.add_task(task_name, total=total)
        return progress
    
    def show_separator(self, char: str = "─"):
        """Show a themed separator line."""
        separator = char * 60
        self.console.print(
            separator,
            style=Style(color=self.theme.get('border', '#626880'))
        )
    
    def show_info_panel(self, title: str, content: str):
        """Show an info panel with theme styling."""
        panel = Panel(
            content,
            title=f"[{self.theme.get('primary', '#8caaee')}]{title}[/]",
            border_style=Style(color=self.theme.get('border', '#626880')),
            padding=(1, 2)
        )
        self.console.print(panel)
    
    def typewriter_effect(self, text: str, delay: float = 0.03):
        """Print text with typewriter effect."""
        for char in text:
            self.console.print(char, end='', style=Style(color=self.theme.get('text', '#c6d0f5')))
            time.sleep(delay)
        self.console.print()
    
    def pulse_text(self, text: str, times: int = 3):
        """Make text pulse by alternating brightness."""
        for i in range(times):
            # Bright
            self.console.print(
                text,
                style=Style(color=self.theme.get('primary', '#8caaee'), bold=True),
                end='\r'
            )
            time.sleep(0.3)
            
            # Dim
            self.console.print(
                text,
                style=Style(color=self.theme.get('primary', '#8caaee'), dim=True),
                end='\r'
            )
            time.sleep(0.3)
        
        # Final bright state
        self.console.print(
            text,
            style=Style(color=self.theme.get('primary', '#8caaee'), bold=True)
        )
    
    def rainbow_text(self, text: str):
        """Print text with rainbow colors (using theme colors)."""
        colors = [
            self.theme.get('primary', '#8caaee'),
            self.theme.get('secondary', '#f4b8e4'),
            self.theme.get('accent', '#babbf1'),
            self.theme.get('success', '#a6d189'),
            self.theme.get('warning', '#e5c890'),
            self.theme.get('info', '#99d1db'),
        ]
        
        styled_text = Text()
        for i, char in enumerate(text):
            color = colors[i % len(colors)]
            styled_text.append(char, style=Style(color=color))
        
        self.console.print(styled_text)


class ThinkingContext:
    """Context manager for thinking/processing animations."""
    
    def __init__(self, console: Console, theme: dict):
        self.console = console
        self.theme = theme
        self.spinner_chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        self.running = False
        
    def __enter__(self):
        """Start the spinner animation."""
        import threading
        
        self.running = True
        
        def animate():
            i = 0
            while self.running:
                spinner = self.spinner_chars[i % len(self.spinner_chars)]
                self.console.print(
                    f"💬 Thinking {spinner}",
                    style=Style(color=self.theme.get('primary', '#8caaee')),
                    end='\r'
                )
                i += 1
                time.sleep(0.1)
            
            # Clear the line
            self.console.print(" " * 40, end='\r')
        
        self.thread = threading.Thread(target=animate, daemon=True)
        self.thread.start()
        
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Stop the spinner animation."""
        self.running = False
        if hasattr(self, 'thread'):
            self.thread.join(timeout=0.5)


def create_ui_effects(console: Console, theme: dict) -> UIEffects:
    """Factory function to create UIEffects instance."""
    return UIEffects(console, theme)
