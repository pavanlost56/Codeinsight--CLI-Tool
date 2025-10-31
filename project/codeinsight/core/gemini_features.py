"""
Gemini CLI-style features for CodeInsight
Multiline input, streaming responses, and enhanced keyboard handling
"""

import sys
from typing import Optional, Callable, List, Dict
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.text import Text
from rich.syntax import Syntax
from rich.table import Table
import time

class CommandSuggester:
    """
    Auto-suggest commands like Gemini CLI when typing / or \
    Shows real-time suggestions as you type
    """
    
    def __init__(self, console: Console):
        self.console = console
    
    def show_help_on_slash(self, user_input: str) -> bool:
        """
        Check if user typed just '/' or '\' and show suggestions.
        Returns True if suggestions were shown, False otherwise.
        """
        stripped = user_input.strip()
        
        # Show all commands when just / is typed
        if stripped == '/':
            SlashCommands.show_suggestions(self.console, '/')
            return True
        
        # Show multiline help when just \ is typed
        if stripped == '\\':
            self._show_multiline_help()
            return True
        
        # Show filtered suggestions for partial commands
        if stripped.startswith('/') and len(stripped) > 1:
            # Check if it's a partial match
            suggestions = SlashCommands.get_suggestions(stripped)
            if suggestions and not any(cmd == stripped for cmd, _ in suggestions):
                # It's a partial match, show suggestions
                SlashCommands.show_suggestions(self.console, stripped)
                return True
        
        return False
    
    def _show_multiline_help(self):
        r"""Show help for multiline input when \ is typed"""
        panel = Panel(
            Text.from_markup(
                "[cyan]📝 Multiline Input Mode[/cyan]\n\n"
                r"Use backslash [yellow]\[/yellow] at the end of a line to continue:\n\n"
                r"[green]+-> [/green]First line [yellow]\[/yellow]\n"
                r"[green]... [/green]Second line [yellow]\[/yellow]\n"
                "[green]... [/green]Third line\n\n"
                "💡 [dim]Press Enter on empty line to submit[/dim]"
            ),
            border_style="cyan",
            title="💡 Tip",
            title_align="left"
        )
        self.console.print()
        self.console.print(panel)
        self.console.print()


class MultilineInput:
    """Handle multiline input like Gemini CLI"""
    
    def __init__(self, console: Console):
        self.console = console
        self.lines = []
        self.prompt_primary = "+-> "
        self.prompt_continuation = "... "
    
    def get_input(self, allow_multiline: bool = True) -> str:
        r"""
        Get user input with multiline support.
        
        - Single line: Just type and press Enter
        - Multiline: End line with \ to continue
        - Submit: Press Enter on empty continuation line or Ctrl+Enter
        """
        self.lines = []
        
        # Get first line
        try:
            first_line = self.console.input(f"[cyan]{self.prompt_primary}[/cyan]").rstrip()
        except (KeyboardInterrupt, EOFError):
            return ""
        
        if not allow_multiline or not first_line.endswith('\\'):
            return first_line
        
        # Multiline mode
        self.lines.append(first_line[:-1].rstrip())  # Remove \ and trailing space
        
        while True:
            try:
                line = self.console.input(f"[cyan]{self.prompt_continuation}[/cyan]").rstrip()
                
                # Empty line submits
                if not line:
                    break
                
                # Line ending with \ continues
                if line.endswith('\\'):
                    self.lines.append(line[:-1].rstrip())
                else:
                    self.lines.append(line)
                    break
                    
            except (KeyboardInterrupt, EOFError):
                # Ctrl+C or Ctrl+D also submits
                break
        
        return '\n'.join(self.lines)


class StreamingDisplay:
    """Display streaming responses like Gemini CLI"""
    
    def __init__(self, console: Console):
        self.console = console
        self.current_text = ""
        self.live_display = None
    
    def start_stream(self, title: str = "CodeInsight"):
        """Start a streaming display"""
        self.current_text = ""
        self.live_display = Live(
            self._create_panel(title),
            console=self.console,
            refresh_per_second=10,
            transient=False
        )
        self.live_display.start()
    
    def update_stream(self, text_chunk: str):
        """Update the streaming display with new text"""
        if self.live_display:
            self.current_text += text_chunk
            self.live_display.update(self._create_panel("CodeInsight"))
    
    def end_stream(self):
        """End the streaming display"""
        if self.live_display:
            self.live_display.stop()
            self.live_display = None
    
    def _create_panel(self, title: str) -> Panel:
        """Create a panel for the current text"""
        text = Text(self.current_text, style="white")
        return Panel(
            text,
            border_style="magenta",
            title=f"[bold magenta]{title}[/bold magenta]",
            title_align="left"
        )


class SyntaxHighlighter:
    """Syntax highlighting for code blocks"""
    
    @staticmethod
    def detect_language(code: str) -> str:
        """Detect programming language from code"""
        # Simple heuristics
        if 'import ' in code and ('from ' in code or 'def ' in code):
            return 'python'
        elif 'function ' in code or 'const ' in code or '=>' in code:
            return 'javascript'
        elif 'class ' in code and '{' in code and ';' in code:
            return 'java'
        elif '#include' in code or 'int main' in code:
            return 'cpp'
        elif '<!DOCTYPE' in code or '<html' in code:
            return 'html'
        elif 'SELECT ' in code.upper() or 'FROM ' in code.upper():
            return 'sql'
        else:
            return 'text'
    
    @staticmethod
    def highlight(code: str, language: Optional[str] = None, theme: str = "monokai") -> Syntax:
        """
        Create syntax-highlighted display of code.
        
        Args:
            code: The code to highlight
            language: Programming language (auto-detect if None)
            theme: Color theme for syntax highlighting
        """
        if language is None:
            language = SyntaxHighlighter.detect_language(code)
        
        return Syntax(
            code,
            language,
            theme=theme,
            line_numbers=len(code.split('\n')) > 10,  # Show line numbers for long code
            word_wrap=True
        )
    
    @staticmethod
    def highlight_response(response: str) -> Optional[str]:
        """
        Detect and highlight code blocks in a full response text.
        Returns None if no code blocks found.
        
        Supports markdown-style code blocks:
        ```language
        code here
        ```
        """
        import re
        
        # Pattern to match ```language\ncode\n```
        pattern = r'```(\w+)?\n(.*?)```'
        matches = list(re.finditer(pattern, response, re.DOTALL))
        
        if not matches:
            return None
        
        # For now, just mark that code blocks were found
        # The actual highlighting happens in the display layer
        return response


class OutputFormatter:
    """Handle different output formats like Gemini CLI"""
    
    def __init__(self, format_type: str = "rich"):
        """
        Initialize output formatter.
        
        Args:
            format_type: One of 'rich', 'text', 'json', 'stream-json'
        """
        self.format_type = format_type
    
    def format_response(self, response: str, metadata: dict = None) -> str:
        """Format response according to output type"""
        if self.format_type == "json":
            import json
            return json.dumps({
                "response": response,
                "metadata": metadata or {},
                "timestamp": time.time()
            }, indent=2)
        
        elif self.format_type == "stream-json":
            import json
            return json.dumps({
                "type": "response",
                "content": response,
                "timestamp": time.time()
            })
        
        elif self.format_type == "text":
            return response
        
        else:  # rich (default)
            return response
    
    def format_error(self, error: str) -> str:
        """Format error message"""
        if self.format_type in ["json", "stream-json"]:
            import json
            return json.dumps({
                "type": "error",
                "error": error,
                "timestamp": time.time()
            })
        return f"Error: {error}"


class KeyboardHandler:
    """Handle keyboard shortcuts like Gemini CLI"""
    
    def __init__(self, console: Console):
        self.console = console
        self.handlers = {}
    
    def register(self, key: str, handler: Callable):
        """Register a keyboard shortcut handler"""
        self.handlers[key] = handler
    
    def handle_interrupt(self):
        """Handle Ctrl+C"""
        self.console.print("\n[yellow]Operation interrupted. Type 'exit' to quit.[/yellow]")
    
    def handle_eof(self):
        """Handle Ctrl+D"""
        self.console.print("\n[cyan]👋 Goodbye![/cyan]")
        sys.exit(0)
    
    def clear_screen(self):
        """Handle Ctrl+L"""
        self.console.clear()


class SlashCommands:
    """Gemini CLI-style slash commands with auto-suggestions"""
    
    COMMANDS = {
        '/help': 'Show available commands',
        '/clear': 'Clear the screen',
        '/exit': 'Exit CodeInsight',
        '/status': 'Show system status',
        '/model': 'List or switch models',
        '/save': 'Save conversation checkpoint',
        '/load': 'Load conversation checkpoint',
        '/history': 'Show command history',
        '/bug': 'Report a bug'
    }
    
    @classmethod
    def is_command(cls, text: str) -> bool:
        """Check if text is a slash command"""
        return text.strip().startswith('/')
    
    @classmethod
    def parse_command(cls, text: str) -> tuple:
        """Parse slash command into (command, args)"""
        parts = text.strip().split(maxsplit=1)
        command = parts[0]
        args = parts[1] if len(parts) > 1 else ""
        return command, args
    
    @classmethod
    def get_suggestions(cls, partial: str) -> List[tuple]:
        """
        Get command suggestions for partial input.
        Returns list of (command, description) tuples.
        """
        if not partial or partial == '/':
            # Show all commands when just / is typed
            return [(cmd, desc) for cmd, desc in cls.COMMANDS.items()]
        
        # Filter commands that start with the partial input
        suggestions = [
            (cmd, desc) 
            for cmd, desc in cls.COMMANDS.items() 
            if cmd.startswith(partial.lower())
        ]
        return suggestions
    
    @classmethod
    def show_suggestions(cls, console: Console, partial: str = '/'):
        """
        Display command suggestions like Gemini CLI.
        Shows a beautiful table of available commands.
        """
        suggestions = cls.get_suggestions(partial)
        
        if not suggestions:
            return
        
        # Create a rich table for suggestions
        table = Table(
            title="💡 Available Commands",
            show_header=True,
            header_style="bold cyan",
            border_style="dim",
            title_style="bold green"
        )
        
        table.add_column("Command", style="cyan", no_wrap=True)
        table.add_column("Description", style="white")
        
        for cmd, desc in suggestions:
            table.add_row(cmd, desc)
        
        console.print()
        console.print(table)
        console.print()
    
    @classmethod
    def get_help(cls) -> str:
        """Get help text for all commands"""
        lines = ["Available slash commands:\n"]
        for cmd, desc in cls.COMMANDS.items():
            lines.append(f"  {cmd:12} - {desc}")
        return '\n'.join(lines)


# Convenience functions
def create_command_suggester(console: Console) -> CommandSuggester:
    """Factory for command suggester"""
    return CommandSuggester(console)

def create_multiline_input(console: Console) -> MultilineInput:
    """Factory for multiline input"""
    return MultilineInput(console)

def create_streaming_display(console: Console) -> StreamingDisplay:
    """Factory for streaming display"""
    return StreamingDisplay(console)

def create_syntax_highlighter() -> SyntaxHighlighter:
    """Factory for syntax highlighter"""
    return SyntaxHighlighter()

def create_output_formatter(format_type: str = "rich") -> OutputFormatter:
    """Factory for output formatter"""
    return OutputFormatter(format_type)

def create_keyboard_handler(console: Console) -> KeyboardHandler:
    """Factory for keyboard handler"""
    return KeyboardHandler(console)
