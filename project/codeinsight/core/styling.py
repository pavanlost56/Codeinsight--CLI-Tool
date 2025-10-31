"""
Styling utilities for consistent UI rendering across CodeInsight.
"""

from rich.style import Style
from rich.text import Text
from rich.panel import Panel
from rich.padding import Padding
from rich.table import Table
from rich.syntax import Syntax
from rich.markdown import Markdown
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from rich.layout import Layout
from typing import Optional, Union, Dict, Any

from .theme import THEME

class StyleManager:
    """Global style management for consistent UI."""
    
    @staticmethod
    def style_text(text: str, style: str = "default") -> Text:
        """Apply themed styling to text."""
        return Text(text, style=style)
    
    @staticmethod
    def panel(
        content: Any,
        title: Optional[str] = None,
        style: Optional[str] = None,
        **kwargs
    ) -> Panel:
        """Create a themed panel."""
        panel_style = THEME.panel_style.copy()
        if style:
            panel_style["border_style"] = style
        if kwargs:
            panel_style.update(kwargs)
            
        return Panel(content, title=title, **panel_style)
    
    @staticmethod
    def code(
        code: str,
        language: str = "",
        line_numbers: bool = True,
        theme: str = "monokai"
    ) -> Syntax:
        """Create syntax-highlighted code block."""
        return Syntax(
            code,
            language,
            theme=theme,
            line_numbers=line_numbers,
            word_wrap=True,
            background_color="default"
        )
    
    @staticmethod
    def table(box: bool = True, **kwargs) -> Table:
        """Create a themed table."""
        from rich.box import ROUNDED
        return Table(
            box=ROUNDED if box else None,
            border_style=THEME.colors.PRIMARY,
            header_style=Style(color=THEME.colors.SECONDARY, bold=True),
            **kwargs
        )
    
    @staticmethod
    def progress(**kwargs) -> Progress:
        """Create a themed progress bar."""
        return Progress(
            SpinnerColumn(THEME.animations.SPINNER_STYLE, style=THEME.colors.PRIMARY),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(complete_style=THEME.colors.PRIMARY),
            **kwargs
        )
    
    @staticmethod
    def markdown(text: str) -> Markdown:
        """Render themed markdown."""
        return Markdown(
            text,
            code_theme="monokai",
            inline_code_theme="monokai",
        )
    
    @staticmethod
    def layout() -> Layout:
        """Create a themed layout."""
        layout = Layout()
        layout.split_column = True
        return layout
    
    @staticmethod
    def status_indicator(active: bool) -> str:
        """Get a themed status indicator."""
        return (
            f"[{THEME.colors.SUCCESS}]●[/{THEME.colors.SUCCESS}]"
            if active else
            f"[{THEME.colors.ERROR}]●[/{THEME.colors.ERROR}]"
        )
    
    @staticmethod
    def section_title(text: str) -> Text:
        """Create a themed section title."""
        return Text(text, style=Style(color=THEME.colors.SECONDARY, bold=True))
    
    @staticmethod
    def command(text: str) -> Text:
        """Style a command example."""
        return Text(f"$ {text}", style=THEME.colors.PRIMARY)

# Global style manager instance
style = StyleManager()