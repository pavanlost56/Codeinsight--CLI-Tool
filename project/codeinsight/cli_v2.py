#!/usr/bin/env python3
"""
CodeInsight v2.0 - Unified Chat CLI Entry Point
Gemini-style interface with local-first AI assistance.
"""

import sys
import click
from rich.console import Console

from .shell import start_unified_chat
from .core.configuration import get_config_manager


__version__ = "2.0.0"


@click.command()
@click.option(
    "--model", "-m",
    help="Model to use (e.g., llama3:8b, mistral:latest)",
    default=None
)
@click.option(
    "--theme", "-t",
    help="UI theme: frappe, mocha, or macchiato",
    type=click.Choice(["frappe", "mocha", "macchiato"], case_sensitive=False),
    default=None
)
@click.option(
    "--url",
    help="Ollama base URL",
    default="http://localhost:11434"
)
@click.option(
    "--legacy",
    is_flag=True,
    help="Launch legacy CLI mode (old commands)"
)
@click.version_option(version=__version__, prog_name="CodeInsight")
def main(model, theme, url, legacy):
    """
    🧠 CodeInsight v2.0 — Local-first AI Dev Assistant
    
    Run 'codeinsight' to start unified chat mode.
    Ask anything: code questions, frameworks, or general topics.
    
    Examples:
        codeinsight
        codeinsight --model mistral:latest
        codeinsight --theme mocha
    
    Inside chat, use slash commands:
        /model <name>  - switch AI model
        /theme <name>  - change UI theme
        /help          - show all commands
        /exit          - quit
    """
    if legacy:
        # Import and run legacy CLI
        console = Console()
        console.print("[yellow]Legacy mode is deprecated. Use unified chat mode instead.[/]")
        console.print("[dim]To use old commands, they will be integrated into slash commands in future versions.[/]\n")
        
        # Import old CLI
        try:
            from .cli import cli as legacy_cli
            legacy_cli()
        except Exception as e:
            console.print(f"[red]Error loading legacy CLI: {e}[/]")
        return
    
    # Launch unified chat (default)
    try:
        start_unified_chat(model=model, theme=theme, base_url=url)
    except KeyboardInterrupt:
        pass
    except Exception as e:
        console = Console()
        console.print(f"[red]Error: {e}[/]")
        sys.exit(1)


if __name__ == "__main__":
    main()
