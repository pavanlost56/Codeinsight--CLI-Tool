"""
Global theme and styling configuration for CodeInsight.
Defines colors, styles, and animations used throughout the application.
"""

from dataclasses import dataclass
from typing import Dict, Any
from enum import Enum

# Theme color palette
class ColorScheme:
    PRIMARY = "cyan"
    SECONDARY = "magenta"
    BACKGROUND = "black"
    FOREGROUND = "bright_white"
    SUCCESS = "bright_green"
    WARNING = "yellow"
    ERROR = "red"
    MUTED = "grey70"
    ACCENT1 = "bright_cyan"
    ACCENT2 = "bright_magenta"

# UI component styles
class StyleConfig:
    BORDERS = "rounded"
    PADDING = (1, 2)
    BOX_STYLE = "ROUNDED"
    ANIMATION_FPS = 15
    TITLE_ALIGN = "left"
    
# Animation configurations
class AnimationConfig:
    BANNER_DELAY = 0.1
    TYPING_SPEED = 0.05
    FADE_DURATION = 0.3
    SPINNER_STYLE = "dots2"

@dataclass
class ThemeConfig:
    """Global theme configuration."""
    colors: ColorScheme = ColorScheme
    styles: StyleConfig = StyleConfig
    animations: AnimationConfig = AnimationConfig
    
    @property
    def rich_theme(self) -> Dict[str, str]:
        """Get theme colors formatted for Rich."""
        return {
            "default": self.colors.FOREGROUND,
            "primary": self.colors.PRIMARY,
            "secondary": self.colors.SECONDARY,
            "success": self.colors.SUCCESS,
            "warning": self.colors.WARNING,
            "error": self.colors.ERROR,
            "muted": self.colors.MUTED,
            "accent1": self.colors.ACCENT1,
            "accent2": self.colors.ACCENT2,
        }
    
    @property
    def panel_style(self) -> Dict[str, Any]:
        """Get default panel styling."""
        return {
            "border_style": self.colors.PRIMARY,
            "padding": self.styles.PADDING,
            "title_align": self.styles.TITLE_ALIGN,
        }
    
    @property
    def box_style(self) -> str:
        """Get box drawing style."""
        return self.styles.BOX_STYLE

# Global theme instance
THEME = ThemeConfig()