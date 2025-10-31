"""
Catppuccin color themes for CodeInsight unified chat.
Implements Frappe, Mocha, Macchiato and many more popular developer themes.
"""

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class ThemeColors:
    """Color palette for a theme."""
    # Base colors
    base: str
    surface: str
    overlay: str
    text: str
    subtext: str
    
    # Accent colors
    primary: str
    secondary: str
    accent: str
    
    # Semantic colors
    success: str
    warning: str
    error: str
    info: str
    
    # UI elements
    border: str
    prompt: str
    ai_response: str
    user_input: str
    command: str
    
    # Theme metadata
    emoji: str = "🎨"
    description: str = "A beautiful theme"
    
    def to_rich_style_dict(self) -> Dict[str, str]:
        """Convert to Rich markup color dict."""
        return {
            "base": self.base,
            "surface": self.surface,
            "overlay": self.overlay,
            "text": self.text,
            "subtext": self.subtext,
            "primary": self.primary,
            "secondary": self.secondary,
            "accent": self.accent,
            "success": self.success,
            "warning": self.warning,
            "error": self.error,
            "info": self.info,
            "border": self.border,
            "prompt": self.prompt,
            "ai": self.ai_response,
            "user": self.user_input,
            "command": self.command,
        }


# Catppuccin Frappe Theme
FRAPPE = ThemeColors(
    base="#303446",
    surface="#414559",
    overlay="#51576d",
    text="#c6d0f5",
    subtext="#a5adce",
    primary="#8caaee",
    secondary="#f4b8e4",
    accent="#babbf1",
    success="#a6d189",
    warning="#e5c890",
    error="#e78284",
    info="#99d1db",
    border="#626880",
    prompt="#ca9ee6",
    ai_response="#8caaee",
    user_input="#f4b8e4",
    command="#e5c890",
    emoji="🌸",
    description="Warm Catppuccin theme with soft purples and blues"
)

# Catppuccin Mocha Theme
MOCHA = ThemeColors(
    base="#1e1e2e",
    surface="#313244",
    overlay="#45475a",
    text="#cdd6f4",
    subtext="#a6adc8",
    primary="#89b4fa",
    secondary="#f5c2e7",
    accent="#b4befe",
    success="#a6e3a1",
    warning="#f9e2af",
    error="#f38ba8",
    info="#94e2d5",
    border="#585b70",
    prompt="#cba6f7",
    ai_response="#89b4fa",
    user_input="#f5c2e7",
    command="#f9e2af",
    emoji="🍫",
    description="Deep dark Catppuccin with vibrant accents"
)

# Catppuccin Macchiato Theme
MACCHIATO = ThemeColors(
    base="#24273a",
    surface="#363a4f",
    overlay="#494d64",
    text="#cad3f5",
    subtext="#a5adcb",
    primary="#8aadf4",
    secondary="#f5bde6",
    accent="#b7bdf8",
    success="#a6da95",
    warning="#eed49f",
    error="#ed8796",
    info="#91d7e3",
    border="#5b6078",
    prompt="#c6a0f6",
    ai_response="#8aadf4",
    user_input="#f5bde6",
    command="#eed49f",
    emoji="☕",
    description="Balanced Catppuccin with medium contrast"
)

# Dracula Theme
DRACULA = ThemeColors(
    base="#282a36",
    surface="#383a59",
    overlay="#44475a",
    text="#f8f8f2",
    subtext="#6272a4",
    primary="#bd93f9",
    secondary="#ff79c6",
    accent="#8be9fd",
    success="#50fa7b",
    warning="#f1fa8c",
    error="#ff5555",
    info="#8be9fd",
    border="#6272a4",
    prompt="#ff79c6",
    ai_response="#bd93f9",
    user_input="#ff79c6",
    command="#f1fa8c",
    emoji="🧛",
    description="Gothic purple theme for night owls"
)

# Nord Theme
NORD = ThemeColors(
    base="#2e3440",
    surface="#3b4252",
    overlay="#434c5e",
    text="#eceff4",
    subtext="#d8dee9",
    primary="#88c0d0",
    secondary="#81a1c1",
    accent="#5e81ac",
    success="#a3be8c",
    warning="#ebcb8b",
    error="#bf616a",
    info="#8fbcbb",
    border="#4c566a",
    prompt="#b48ead",
    ai_response="#88c0d0",
    user_input="#81a1c1",
    command="#ebcb8b",
    emoji="❄️",
    description="Arctic-inspired cool blues and greys"
)

# Solarized Dark Theme
SOLARIZED_DARK = ThemeColors(
    base="#002b36",
    surface="#073642",
    overlay="#586e75",
    text="#fdf6e3",
    subtext="#93a1a1",
    primary="#268bd2",
    secondary="#6c71c4",
    accent="#2aa198",
    success="#859900",
    warning="#b58900",
    error="#dc322f",
    info="#2aa198",
    border="#586e75",
    prompt="#d33682",
    ai_response="#268bd2",
    user_input="#6c71c4",
    command="#b58900",
    emoji="☀️",
    description="Precision colors for machines and people"
)

# One Dark Theme
ONE_DARK = ThemeColors(
    base="#282c34",
    surface="#2c323c",
    overlay="#3e4451",
    text="#abb2bf",
    subtext="#5c6370",
    primary="#61afef",
    secondary="#c678dd",
    accent="#56b6c2",
    success="#98c379",
    warning="#e5c07b",
    error="#e06c75",
    info="#56b6c2",
    border="#3e4451",
    prompt="#c678dd",
    ai_response="#61afef",
    user_input="#c678dd",
    command="#e5c07b",
    emoji="💻",
    description="Atom's iconic dark theme"
)

# Monokai Theme
MONOKAI = ThemeColors(
    base="#272822",
    surface="#3e3d32",
    overlay="#49483e",
    text="#f8f8f2",
    subtext="#75715e",
    primary="#66d9ef",
    secondary="#f92672",
    accent="#a6e22e",
    success="#a6e22e",
    warning="#e6db74",
    error="#f92672",
    info="#66d9ef",
    border="#49483e",
    prompt="#ae81ff",
    ai_response="#66d9ef",
    user_input="#f92672",
    command="#e6db74",
    emoji="🎨",
    description="Classic Monokai with vibrant colors"
)

# Gruvbox Dark Theme
GRUVBOX = ThemeColors(
    base="#282828",
    surface="#3c3836",
    overlay="#504945",
    text="#ebdbb2",
    subtext="#a89984",
    primary="#83a598",
    secondary="#d3869b",
    accent="#8ec07c",
    success="#b8bb26",
    warning="#fabd2f",
    error="#fb4934",
    info="#83a598",
    border="#504945",
    prompt="#d3869b",
    ai_response="#83a598",
    user_input="#d3869b",
    command="#fabd2f",
    emoji="🌻",
    description="Retro groove with warm earthy tones"
)

# Tokyo Night Theme
TOKYO_NIGHT = ThemeColors(
    base="#1a1b26",
    surface="#24283b",
    overlay="#414868",
    text="#c0caf5",
    subtext="#a9b1d6",
    primary="#7aa2f7",
    secondary="#bb9af7",
    accent="#7dcfff",
    success="#9ece6a",
    warning="#e0af68",
    error="#f7768e",
    info="#7dcfff",
    border="#414868",
    prompt="#bb9af7",
    ai_response="#7aa2f7",
    user_input="#bb9af7",
    command="#e0af68",
    emoji="🌃",
    description="Night in Tokyo with neon lights"
)

# GitHub Dark Theme
GITHUB_DARK = ThemeColors(
    base="#0d1117",
    surface="#161b22",
    overlay="#21262d",
    text="#c9d1d9",
    subtext="#8b949e",
    primary="#58a6ff",
    secondary="#bc8cff",
    accent="#56d364",
    success="#3fb950",
    warning="#d29922",
    error="#f85149",
    info="#58a6ff",
    border="#30363d",
    prompt="#bc8cff",
    ai_response="#58a6ff",
    user_input="#bc8cff",
    command="#d29922",
    emoji="🐙",
    description="GitHub's modern dark interface"
)

# Ayu Dark Theme
AYU_DARK = ThemeColors(
    base="#0f1419",
    surface="#1f2430",
    overlay="#272d38",
    text="#e6e1cf",
    subtext="#5c6773",
    primary="#59c2ff",
    secondary="#d2a6ff",
    accent="#95e6cb",
    success="#aad94c",
    warning="#ffb454",
    error="#f07178",
    info="#59c2ff",
    border="#272d38",
    prompt="#d2a6ff",
    ai_response="#59c2ff",
    user_input="#d2a6ff",
    command="#ffb454",
    emoji="🎭",
    description="Simple, bright and elegant"
)


THEMES: Dict[str, ThemeColors] = {
    "frappe": FRAPPE,
    "mocha": MOCHA,
    "macchiato": MACCHIATO,
    "dracula": DRACULA,
    "nord": NORD,
    "solarized_dark": SOLARIZED_DARK,
    "one_dark": ONE_DARK,
    "monokai": MONOKAI,
    "gruvbox": GRUVBOX,
    "tokyo_night": TOKYO_NIGHT,
    "github_dark": GITHUB_DARK,
    "ayu_dark": AYU_DARK,
}


def get_theme(name: str) -> ThemeColors:
    """Get theme by name, default to Frappe."""
    return THEMES.get(name.lower().replace(" ", "_").replace("-", "_"), FRAPPE)


def list_themes() -> list[str]:
    """Return list of available theme names."""
    return list(THEMES.keys())


def get_theme_display_names() -> Dict[str, str]:
    """Get mapping of theme keys to display names with emojis."""
    return {
        key: f"{theme.emoji} {key.replace('_', ' ').title()}"
        for key, theme in THEMES.items()
    }


def format_with_theme(text: str, color_key: str, theme: ThemeColors) -> str:
    """Format text with theme color using Rich markup."""
    color_map = theme.to_rich_style_dict()
    color = color_map.get(color_key, theme.text)
    return f"[{color}]{text}[/{color}]"
