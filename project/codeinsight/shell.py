"""
Interactive shell for CodeInsight unified chat mode.
Implements Gemini-style animated UI with prompt_toolkit and Rich.
"""

import asyncio
import os
import sys
from typing import Optional
from pathlib import Path

from prompt_toolkit import PromptSession
from prompt_toolkit.history import FileHistory
from prompt_toolkit.auto_suggest import AutoSuggestFromHistory
from prompt_toolkit.styles import Style as PTStyle
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.live import Live
from rich.spinner import Spinner
from rich.markdown import Markdown

from .core.llm_adapter import get_llm_adapter, LLMAdapter
from .core.router import CommandRouter
from .core.themes import get_theme, ThemeColors, THEMES
from .core.configuration import get_config_manager
from .core.ui_effects import create_ui_effects, UIEffects


class UnifiedChatShell:
    """Main interactive shell for CodeInsight unified chat."""
    
    def __init__(
        self,
        model: Optional[str] = None,
        theme: Optional[str] = None,
        base_url: str = "http://localhost:11434"
    ):
        self.console = Console()
        self.config_manager = get_config_manager()
        
        # Load preferences
        saved_model = self.config_manager.get_setting("default_model", "llama3:8b")
        saved_theme = self.config_manager.get_setting("theme", "frappe")
        
        self.model = model or saved_model
        self.theme_name = theme or saved_theme
        self.theme = get_theme(self.theme_name)
        self.theme_dict = self.theme.to_rich_style_dict()
        self.base_url = base_url
        
        # Initialize UI effects
        self.ui_effects = create_ui_effects(self.console, self.theme_dict)
        
        # Initialize LLM adapter
        self.llm = get_llm_adapter(base_url, self.model, self.console)
        
        # Initialize command router
        self.router = CommandRouter(self.llm, self.console, self.config_manager, self.ui_effects)
        self.router.current_theme_name = self.theme_name
        self.router.current_theme = self.theme
        
        # Setup prompt history
        history_dir = Path.home() / ".codeinsight"
        history_dir.mkdir(exist_ok=True)
        self.history_file = history_dir / "chat_history.txt"
        
        # Create prompt session
        self.session = PromptSession(
            history=FileHistory(str(self.history_file)),
            auto_suggest=AutoSuggestFromHistory(),
        )
        
        # Track if we should exit
        self.should_exit = False
    
    def show_banner(self):
        """Display animated welcome banner with ASCII art."""
        self.ui_effects.show_banner(version="2.1", animate=True)
        
        # Show theme and model info
        theme_obj = THEMES.get(self.theme_name)
        emoji = theme_obj.emoji if theme_obj else "🎨"
        
        info = Text()
        info.append(f"Theme: ", style="dim")
        info.append(f"{self.theme_name} {emoji}", style=self.theme.accent)
        info.append(f" | Model: ", style="dim")
        info.append(f"{self.llm.current_model}", style=self.theme.primary)
        
        self.console.print(info)
        self.console.print()
        
        # Show command hints
        help_text = Text()
        help_text.append("Type anything or use commands:\n", style="dim")
        help_text.append("  /model  ", style=self.theme.command)
        help_text.append("– change active model\n", style="dim")
        help_text.append("  /theme  ", style=self.theme.command)
        help_text.append("– switch UI theme\n", style="dim")
        help_text.append("  /clear  ", style=self.theme.command)
        help_text.append("– clear chat\n", style="dim")
        help_text.append("  /help   ", style=self.theme.command)
        help_text.append("– show all commands\n", style="dim")
        help_text.append("  /exit   ", style=self.theme.command)
        help_text.append("– quit session\n", style="dim")
        
        self.console.print(help_text)
        self.ui_effects.show_separator()
        self.console.print()
    
    def check_ollama_connection(self) -> bool:
        """Check if Ollama is running and show status."""
        if not self.llm.check_connection():
            self.console.print(
                f"[{self.theme.warning}]⚠️  Warning: Cannot connect to Ollama at {self.base_url}[/]"
            )
            self.console.print(
                f"[{self.theme.subtext}]Please make sure Ollama is running:[/]"
            )
            self.console.print(
                f"[{self.theme.subtext}]  → ollama serve[/]\n"
            )
            return False
        return True
    
    def get_prompt_text(self) -> str:
        """Get formatted prompt text."""
        username = os.getenv("USER") or os.getenv("USERNAME") or "You"
        return f"{username} › "
    
    def create_prompt_style(self) -> PTStyle:
        """Create prompt_toolkit style from theme."""
        return PTStyle.from_dict({
            'prompt': self.theme.prompt,
            '': self.theme.text,
        })
    
    async def display_streaming_response(self, prompt: str):
        """Display AI response with streaming animation."""
        separator = f"[{self.theme.border}]{'─' * 60}[/]"
        
        # Show AI thinking indicator
        self.console.print()
        
        # Create response container
        response_text = ""
        
        # Use Live display for streaming
        with Live(
            Panel(
                Spinner("dots", text="Thinking...", style=self.theme.ai_response),
                border_style=self.theme.border,
                padding=(0, 2)
            ),
            console=self.console,
            refresh_per_second=10
        ) as live:
            try:
                # Stream response
                first_token = True
                async for token in self.llm.stream_response(prompt):
                    if first_token:
                        # Clear spinner and start showing response
                        first_token = False
                        response_text = token
                    else:
                        response_text += token
                    
                    # Update display
                    live.update(
                        Panel(
                            Markdown(response_text) if "```" in response_text else Text(response_text),
                            title=f"[{self.theme.ai_response}]🪄 CodeInsight[/]",
                            title_align="left",
                            border_style=self.theme.border,
                            padding=(0, 2)
                        )
                    )
                
            except Exception as e:
                self.console.print(f"[{self.theme.error}]Error: {str(e)}[/]")
        
        self.console.print(separator)
        self.console.print()
    
    async def run(self):
        """Main interactive loop."""
        # Show banner
        self.show_banner()
        
        # Check connection
        connected = self.check_ollama_connection()
        if not connected:
            self.console.print(
                f"[{self.theme.subtext}]You can still use commands like /help, /status, /model[/]\n"
            )
        
        # Main loop
        while not self.should_exit:
            try:
                # Get user input
                user_input = await asyncio.to_thread(
                    self.session.prompt,
                    self.get_prompt_text(),
                    style=self.create_prompt_style()
                )
                
                # Skip empty input
                if not user_input.strip():
                    continue
                
                # Check if it's a command
                if self.router.is_command(user_input):
                    should_exit, message = await self.router.route(user_input)
                    
                    if should_exit:
                        self.should_exit = True
                        break
                    
                    # Handle special messages
                    if message == "screen_cleared":
                        self.show_banner()
                    elif message == "theme_changed":
                        # Update theme and UI effects
                        self.theme = self.router.current_theme
                        self.theme_name = self.router.current_theme_name
                        self.theme_dict = self.theme.to_rich_style_dict()
                        self.ui_effects = create_ui_effects(self.console, self.theme_dict)
                        self.router.ui_effects = self.ui_effects
                        self.show_banner()
                    
                    continue
                
                # Regular chat message - send to LLM
                if not connected:
                    self.console.print(
                        f"[{self.theme.error}]Cannot send message: Ollama not connected[/]"
                    )
                    self.console.print(
                        f"[{self.theme.subtext}]Use /status to check connection[/]\n"
                    )
                    continue
                
                # Stream AI response
                await self.display_streaming_response(user_input)
                
            except KeyboardInterrupt:
                # Handle Ctrl+C gracefully
                self.console.print(
                    f"\n[{self.theme.subtext}]Use /exit to quit[/]\n"
                )
                continue
            
            except EOFError:
                # Handle Ctrl+D
                self.should_exit = True
                break
            
            except Exception as e:
                self.console.print(
                    f"[{self.theme.error}]Unexpected error: {str(e)}[/]\n"
                )
                continue
        
        # Cleanup
        self.console.print()


def start_unified_chat(
    model: Optional[str] = None,
    theme: Optional[str] = None,
    base_url: str = "http://localhost:11434"
):
    """
    Start the unified chat shell.
    
    Args:
        model: Model name to use (optional, defaults to saved preference)
        theme: Theme name to use (optional, defaults to saved preference)
        base_url: Ollama base URL
    """
    shell = UnifiedChatShell(model, theme, base_url)
    
    # Run async event loop
    try:
        asyncio.run(shell.run())
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    start_unified_chat()
