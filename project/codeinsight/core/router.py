"""
Command router for slash commands in unified chat mode.
Handles /model, /theme, /clear, /exit, and other special commands.
"""

import os
import asyncio
from typing import Optional, Tuple, Dict, Any, List
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from prompt_toolkit.shortcuts import radiolist_dialog
from prompt_toolkit.styles import Style as PTStyle

from .themes import get_theme, list_themes, ThemeColors, get_theme_display_names, THEMES
from .llm_adapter import LLMAdapter


class CommandRouter:
    """Routes and handles slash commands."""
    
    def __init__(
        self,
        llm_adapter: LLMAdapter,
        console: Console,
        config_manager: Any = None,
        ui_effects: Any = None
    ):
        self.llm = llm_adapter
        self.console = console
        self.config_manager = config_manager
        self.ui_effects = ui_effects
        self.current_theme_name = "frappe"
        self.current_theme = get_theme(self.current_theme_name)
        
        # Command registry
        self.commands = {
            "/model": self._handle_model,
            "/theme": self._handle_theme,
            "/clear": self._handle_clear,
            "/exit": self._handle_exit,
            "/quit": self._handle_exit,
            "/help": self._handle_help,
            "/status": self._handle_status,
            "/history": self._handle_history,
            "/reset": self._handle_reset,
        }
    
    def is_command(self, text: str) -> bool:
        """Check if text is a slash command."""
        return text.strip().startswith("/")
    
    async def route(self, command: str) -> Tuple[bool, Optional[str]]:
        """
        Route command to appropriate handler.
        
        Returns:
            Tuple of (should_exit, optional_message)
        """
        parts = command.strip().split(maxsplit=1)
        cmd = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""
        
        if cmd in self.commands:
            return await self.commands[cmd](args)
        else:
            self._show_error(f"Unknown command: {cmd}")
            self._show_hint("Type /help to see available commands")
            return False, None
    
    async def _handle_model(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /model <name> command with interactive selector."""
        if args:
            # Direct model switch
            model_name = args.strip()
            if self.llm.switch_model(model_name):
                if self.ui_effects:
                    self.ui_effects.show_model_switch_animation(self.llm.current_model)
                else:
                    self._show_success(f"Model switched → {self.llm.current_model}")
                if self.config_manager:
                    self.config_manager.set_setting("default_model", self.llm.current_model)
            else:
                self._show_error(f"Model '{model_name}' not found")
                self._show_hint("Use /model to see available models")
            return False, None
        
        # Interactive selector
        models = self.llm.get_available_models()
        if not models:
            self._show_error("No models available. Is Ollama running?")
            return False, None
        
        # Create radio list options
        values = [(model, model) for model in models]
        
        # Show selector dialog
        try:
            result = radiolist_dialog(
                title="🧠 Select AI Model",
                text="Use ↑/↓ to navigate, Enter to select, Esc to cancel",
                values=values,
                style=self._get_pt_style()
            )
            selected = await asyncio.to_thread(result.run)
            
            if selected and selected != self.llm.current_model:
                if self.llm.switch_model(selected):
                    if self.ui_effects:
                        self.ui_effects.show_model_switch_animation(self.llm.current_model)
                    else:
                        self._show_success(f"Model switched → {self.llm.current_model}")
                    if self.config_manager:
                        self.config_manager.set_setting("default_model", self.llm.current_model)
            elif selected == self.llm.current_model:
                self._show_info(f"Already using {selected}")
        except Exception as e:
            # User cancelled or error occurred
            pass
        
        return False, None
    
    async def _handle_theme(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /theme <name> command with interactive selector."""
        if args:
            # Direct theme switch
            theme_name = args.strip().lower().replace(" ", "_").replace("-", "_")
            if theme_name in list_themes():
                self.current_theme_name = theme_name
                self.current_theme = get_theme(theme_name)
                
                # Get theme emoji
                theme_obj = THEMES.get(theme_name)
                emoji = theme_obj.emoji if theme_obj else "🎨"
                
                if self.ui_effects:
                    self.ui_effects.show_theme_switch_animation(theme_name, emoji)
                else:
                    self._show_success(f"Theme switched → {theme_name} {emoji}")
                
                if self.config_manager:
                    self.config_manager.set_setting("theme", theme_name)
                
                return False, "theme_changed"
            else:
                self._show_error(f"Theme '{theme_name}' not found")
                self._show_hint(f"Available themes: {', '.join(list_themes())}")
            return False, None
        
        # Interactive selector
        theme_names = list_themes()
        display_names = get_theme_display_names()
        
        # Create radio list with emojis
        values = [(theme_key, display_names[theme_key]) for theme_key in theme_names]
        
        # Show selector dialog
        try:
            result = radiolist_dialog(
                title="🎨 Select UI Theme",
                text="Use ↑/↓ to navigate, Enter to select, Esc to cancel",
                values=values,
                style=self._get_pt_style()
            )
            selected = await asyncio.to_thread(result.run)
            
            if selected and selected != self.current_theme_name:
                self.current_theme_name = selected
                self.current_theme = get_theme(selected)
                
                # Get theme emoji
                theme_obj = THEMES.get(selected)
                emoji = theme_obj.emoji if theme_obj else "🎨"
                
                if self.ui_effects:
                    self.ui_effects.show_theme_switch_animation(selected, emoji)
                else:
                    self._show_success(f"Theme switched → {selected} {emoji}")
                
                if self.config_manager:
                    self.config_manager.set_setting("theme", selected)
                
                return False, "theme_changed"
            elif selected == self.current_theme_name:
                self._show_info(f"Already using {selected}")
        except Exception as e:
            # User cancelled or error occurred
            pass
        
        return False, None
    
    def _get_pt_style(self) -> PTStyle:
        """Get prompt_toolkit style from current theme."""
        return PTStyle.from_dict({
            'dialog': f'bg:{self.current_theme.surface}',
            'dialog.body': f'bg:{self.current_theme.base} {self.current_theme.text}',
            'dialog frame.label': f'{self.current_theme.primary} bold',
            'dialog.body label': f'{self.current_theme.text}',
            'button': f'bg:{self.current_theme.overlay}',
            'button.focused': f'bg:{self.current_theme.primary} {self.current_theme.base}',
            'radio-checked': f'{self.current_theme.success}',
            'radio': f'{self.current_theme.subtext}',
        })
    
    async def _handle_clear(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /clear command."""
        # Clear screen
        os.system('cls' if os.name == 'nt' else 'clear')
        return False, "screen_cleared"
    
    async def _handle_exit(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /exit or /quit command."""
        self.console.print(f"\n[{self.current_theme.subtext}]👋 Thanks for using CodeInsight![/]\n")
        return True, None
    
    async def _handle_help(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /help command."""
        help_text = Text()
        help_text.append("Available Commands\n\n", style="bold")
        
        commands_info = [
            ("/model", "Interactive model selector (or /model <name> to switch directly)"),
            ("/theme", "Interactive theme selector (or /theme <name> to switch directly)"),
            ("/clear", "Clear the screen"),
            ("/history", "Show conversation history count"),
            ("/reset", "Reset conversation history"),
            ("/status", "Show connection and system status"),
            ("/help", "Show this help message"),
            ("/exit or /quit", "Exit CodeInsight"),
        ]
        
        for cmd, desc in commands_info:
            help_text.append(f"  {cmd}", style=self.current_theme.command)
            help_text.append(f"\n    {desc}\n", style="dim")
        
        help_text.append("\n💡 Tip: ", style="bold")
        help_text.append("Just type naturally for AI assistance with code or general questions!", style="dim")
        
        panel = Panel(
            help_text,
            border_style=self.current_theme.border,
            padding=(1, 2)
        )
        self.console.print(panel)
        return False, None
    
    async def _handle_status(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /status command."""
        connected = self.llm.check_connection()
        models = self.llm.get_available_models()
        
        status_text = Text()
        status_text.append("System Status\n\n", style="bold")
        
        # Connection status
        status_text.append("Connection: ", style="dim")
        if connected:
            status_text.append("✓ Connected\n", style=self.current_theme.success)
        else:
            status_text.append("✗ Disconnected\n", style=self.current_theme.error)
        
        # Current model
        status_text.append("Model: ", style="dim")
        status_text.append(f"{self.llm.current_model}\n", style=self.current_theme.primary)
        
        # Theme
        status_text.append("Theme: ", style="dim")
        theme_obj = THEMES.get(self.current_theme_name)
        emoji = theme_obj.emoji if theme_obj else "🎨"
        status_text.append(f"{self.current_theme_name} {emoji}\n", style=self.current_theme.secondary)
        
        # Available models
        status_text.append("Available models: ", style="dim")
        status_text.append(f"{len(models)}\n", style=self.current_theme.info)
        
        # History
        history_count = len(self.llm.conversation_history) // 2
        status_text.append("Conversation turns: ", style="dim")
        status_text.append(f"{history_count}", style=self.current_theme.accent)
        
        panel = Panel(
            status_text,
            border_style=self.current_theme.border,
            padding=(1, 2)
        )
        self.console.print(panel)
        return False, None
    
    async def _handle_history(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /history command."""
        count = len(self.llm.conversation_history) // 2
        self._show_info(f"Conversation history: {count} exchanges")
        if count > 0:
            self._show_hint("Use /reset to clear history")
        return False, None
    
    async def _handle_reset(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /reset command."""
        self.llm.clear_history()
        self._show_success("Conversation history cleared")
        return False, None
    
    # Helper methods for styled output
    def _show_success(self, message: str):
        """Display success message."""
        self.console.print(f"[{self.current_theme.success}]✅ {message}[/]")
    
    def _show_error(self, message: str):
        """Display error message."""
        self.console.print(f"[{self.current_theme.error}]❌ {message}[/]")
    
    def _show_info(self, message: str):
        """Display info message."""
        self.console.print(f"[{self.current_theme.info}]ℹ️  {message}[/]")
    
    def _show_hint(self, message: str):
        """Display hint message."""
        self.console.print(f"[{self.current_theme.subtext}]💡 {message}[/]")
    
    async def _handle_status(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /status command."""
        connected = self.llm.check_connection()
        models = self.llm.get_available_models()
        
        status_text = Text()
        status_text.append("System Status\n\n", style="bold")
        
        # Connection status
        status_text.append("Connection: ", style="dim")
        if connected:
            status_text.append("✓ Connected\n", style=self.current_theme.success)
        else:
            status_text.append("✗ Disconnected\n", style=self.current_theme.error)
        
        # Current model
        status_text.append("Model: ", style="dim")
        status_text.append(f"{self.llm.current_model}\n", style=self.current_theme.primary)
        
        # Theme
        status_text.append("Theme: ", style="dim")
        status_text.append(f"{self.current_theme_name}\n", style=self.current_theme.secondary)
        
        # Available models
        status_text.append("Available models: ", style="dim")
        status_text.append(f"{len(models)}\n", style=self.current_theme.info)
        
        # History
        history_count = len(self.llm.conversation_history) // 2
        status_text.append("Conversation turns: ", style="dim")
        status_text.append(f"{history_count}", style=self.current_theme.accent)
        
        panel = Panel(
            status_text,
            border_style=self.current_theme.border,
            padding=(1, 2)
        )
        self.console.print(panel)
        return False, None
    
    async def _handle_history(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /history command."""
        count = len(self.llm.conversation_history) // 2
        self._show_info(f"Conversation history: {count} exchanges")
        if count > 0:
            self._show_hint("Use /reset to clear history")
        return False, None
    
    async def _handle_reset(self, args: str) -> Tuple[bool, Optional[str]]:
        """Handle /reset command."""
        self.llm.clear_history()
        self._show_success("Conversation history cleared")
        return False, None
    
    # Helper methods for styled output
    def _show_success(self, message: str):
        """Display success message."""
        self.console.print(f"[{self.current_theme.success}]✅ {message}[/]")
    
    def _show_error(self, message: str):
        """Display error message."""
        self.console.print(f"[{self.current_theme.error}]❌ {message}[/]")
    
    def _show_info(self, message: str):
        """Display info message."""
        self.console.print(f"[{self.current_theme.info}]ℹ️  {message}[/]")
    
    def _show_hint(self, message: str):
        """Display hint message."""
        self.console.print(f"[{self.current_theme.subtext}]💡 {message}[/]")
