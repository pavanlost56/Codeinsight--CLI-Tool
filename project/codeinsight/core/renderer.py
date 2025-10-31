"""
UI rendering engine for consistent output across CodeInsight.
"""

from rich.console import Console, ConsoleOptions, RenderableType
from rich.live import Live
from rich.text import Text
from rich.table import Table
from rich.padding import Padding
from rich.panel import Panel
from rich.layout import Layout
from typing import Any, Dict, List, Optional, Union
import time

from .theme import THEME
from .styling import style

class RenderEngine:
    """Handles all UI rendering with consistent styling."""
    
    def __init__(self, console: Optional[Console] = None):
        self.console = console or Console()
        
    def banner(self, animate: bool = True):
        """Render application banner."""
        BANNER = f"""
╔════════════════════════════════════════════╗
║   _____ _____ _____ _____ _____ _____ _   ║
║  |     |     |   __|     |   | |   __|_|  ║
║  |   --|  |  |   __|  |  | | | |__   | |  ║
║  |_____|_____|_____|_____|_|___|_____|_|   ║
║                                            ║
║        [primary]CodeInsight[/primary] • [secondary]CLI[/secondary]        ║
╚════════════════════════════════════════════╝
        """
        
        if animate:
            with Live(refresh_per_second=THEME.styles.ANIMATION_FPS) as live:
                for line in BANNER.split('\n'):
                    live.update(Text.from_markup(line))
                    time.sleep(THEME.animations.BANNER_DELAY)
        else:
            self.console.print(Text.from_markup(BANNER))
    
    def status(self, items: Dict[str, bool]):
        """Render system status."""
        table = style.table(show_header=False, box=None)
        table.add_column(style="primary")
        table.add_column()
        table.add_column(style="muted")
        
        for name, active in items.items():
            table.add_row(
                style.status_indicator(active),
                Text(name, style="default"),
                Text("Active" if active else "Inactive", style="muted")
            )
            
        self.console.print(style.panel(table, title="System Status"))
    
    def code_example(self, code: str, language: str, title: Optional[str] = None):
        """Render a code example."""
        syntax = style.code(code, language)
        self.console.print(style.panel(
            syntax,
            title=title or language
        ))
    
    def section(self, title: str, content: Union[str, RenderableType]):
        """Render a titled section."""
        if isinstance(content, str):
            content = Text(content)
        
        self.console.print(style.panel(
            content,
            title=style.section_title(title)
        ))
    
    def command_example(self, command: str, description: Optional[str] = None):
        """Render a command example."""
        content = [style.command(command)]
        if description:
            content.append(Text(f"\n{description}", style="muted"))
            
        self.console.print(Padding(
            Text.assemble(*content),
            pad=(1, 2)
        ))
    
    def table(self, headers: List[str], rows: List[List[Any]], title: Optional[str] = None):
        """Render a data table."""
        table = style.table(title=title, show_header=True)
        
        for header in headers:
            table.add_column(header)
            
        for row in rows:
            table.add_row(*[str(cell) for cell in row])
            
        self.console.print(table)
    
    def message(self, text: str, level: str = "info"):
        """Render a message with appropriate styling."""
        style_map = {
            "info": THEME.colors.PRIMARY,
            "success": THEME.colors.SUCCESS,
            "warning": THEME.colors.WARNING,
            "error": THEME.colors.ERROR
        }
        
        icon_map = {
            "info": "ℹ",
            "success": "✓",
            "warning": "⚠",
            "error": "✗"
        }
        
        msg_style = style_map.get(level, "default")
        icon = icon_map.get(level, "")
        
        self.console.print(style.panel(
            Text(text),
            title=f"{icon} {level.title()}",
            style=msg_style
        ))
    
    def prompt(self, message: str, password: bool = False) -> str:
        """Render an input prompt."""
        from rich.prompt import Prompt
        return Prompt.ask(
            Text(message, style="primary"),
            password=password
        )
    
    def confirm(self, message: str) -> bool:
        """Render a confirmation prompt."""
        response = self.prompt(f"{message} (y/n)")
        return response.lower().startswith('y')
    
    def progress(self, **kwargs) -> Progress:
        """Create a themed progress bar."""
        return style.progress(**kwargs)

# Global render engine instance
renderer = RenderEngine()