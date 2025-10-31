# 🌟 CodeInsight Gemini UI Guide

## Overview

CodeInsight now features a **Gemini-inspired terminal interface** with:
- ✨ Fluid animations and glowing effects
- 🎨 Neon cyan/magenta color scheme
- 🔮 Animated banners with pulse effects
- ⚡ Dynamic input with breathing cursor
- 📊 Gradient panels and smooth transitions
- 🚀 Real-time progress animations

---

## Quick Start

### 1. Run the Demo
See all Gemini UI features in action:

```bash
cd project
python demo_gemini_ui.py
```

### 2. Start Interactive Mode
Launch the full Gemini-themed REPL:

```bash
codeinsight -i
# or
python -m codeinsight.cli -i
```

### 3. Try Commands

```bash
# Show help
codeinsight --help

# Test the theme
codeinsight test

# List frameworks
codeinsight frameworks

# Update a framework
codeinsight update react
```

---

## Features Implemented

### 🎭 Animated Banner
- **Location**: `core/theme_gemini.py` → `GeminiConsole.print_banner()`
- **Features**: 
  - Smooth fade-in animation
  - Pulsing glow effect (alternates cyan/magenta)
  - Configurable animation speed

**Usage:**
```python
from codeinsight.core.theme_gemini import gemini_console

gemini_console.print_banner(animate=True, pulse=True)
```

---

### 💬 Dynamic Input Prompt
- **Location**: `core/theme_gemini.py` → `GeminiConsole.prompt_dynamic()`
- **Features**:
  - Breathing cursor animation (▌)
  - Placeholder text fade
  - History-based suggestions
  - Suggestion footer with related queries

**Usage:**
```python
# Simple prompt
user_input = gemini_console.prompt("Enter your query:")

# Dynamic prompt with history
history = ["How do I use React hooks?", "What is useState?"]
user_input = gemini_console.prompt_dynamic(
    placeholder="Ask me anything...",
    history=history
)
```

---

### 📦 Gradient Panels
Pre-styled panel types for different message levels:

**Success Panel** (Green)
```python
gemini_console.success("✓ Operation completed successfully!")
```

**Warning Panel** (Yellow)
```python
gemini_console.warning("⚠ Ollama service not detected")
```

**Error Panel** (Red)
```python
gemini_console.error("✗ Connection failed")
```

**Info Panel** (Cyan)
```python
gemini_console.info("ℹ Using cached results", style="bright_cyan")
```

**Section Panel** (Custom)
```python
gemini_console.section(
    "[bold bright_cyan]Query Results[/bold bright_cyan]",
    "Found 15 relevant chunks..."
)
```

---

### 💻 Code Blocks with Syntax Highlighting
```python
code = '''
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
'''

gemini_console.code_block(code, language="python")
```

Supports all Pygments languages: `python`, `javascript`, `typescript`, `go`, `rust`, etc.

---

### 📊 Animated Progress Bars
```python
import time

with gemini_console.progress(total=100) as progress:
    task = progress.add_task("[bright_cyan]Indexing docs...", total=100)
    for i in range(0, 100, 10):
        time.sleep(0.2)
        progress.update(task, advance=10)

gemini_console.success("Indexing complete!")
```

---

### 🌊 Streaming Output (Simulated)
For LLM responses, simulate streaming:

```python
from rich.live import Live
from rich.panel import Panel
from rich.text import Text

response_lines = [
    "React Hooks are functions...",
    "Key hooks include:",
    "• useState",
    "• useEffect"
]

with Live(console=gemini_console.console, refresh_per_second=10) as live:
    accumulated = ""
    for line in response_lines:
        accumulated += line + "\n"
        panel = Panel(
            Text(accumulated.strip()),
            title="[magenta]CodeInsight Response[/magenta]",
            border_style="cyan"
        )
        live.update(panel)
        time.sleep(0.3)
```

---

## Interactive Mode Commands

When running `codeinsight -i`:

| Command | Description |
|---------|-------------|
| `help` or `?` | Show available commands |
| `status` | Display system status with animated banner |
| `frameworks` | List supported frameworks |
| `update <framework>` | Update framework docs with progress animation |
| `exit`, `quit`, `q` | Exit interactive mode |

---

## Customization

### Color Scheme
Edit `core/theme_gemini.py` → `GEMINI_THEME`:

```python
GEMINI_THEME = Theme({
    "banner": "bold cyan",        # Banner title
    "accent": "magenta",          # Accent elements
    "prompt": "bright_cyan",      # Input prompt
    "success": "bright_green",    # Success messages
    "warning": "yellow",          # Warnings
    "error": "red",               # Errors
    "highlight": "bright_cyan",   # Highlights
    "dim": "grey70",              # Dimmed text
    "border": "cyan",             # Panel borders
})
```

### Banner Design
Modify `GEMINI_BANNER` in `core/theme_gemini.py`:

```python
GEMINI_BANNER = [
    "╔════════════════════════════════════════════╗",
    "║        Your Custom Banner Here!         ║",
    "╚════════════════════════════════════════════╝",
]
```

### Animation Speed
Adjust in `GeminiConsole.print_banner()`:

```python
# Faster animation
time.sleep(0.08)  # Default: 0.12

# More refresh cycles
with Live(refresh_per_second=12, ...) as live:  # Default: 8
```

---

## Integration with Existing Code

### Replace Old Prompts
**Before:**
```python
from rich.prompt import Prompt
user_input = Prompt.ask("Enter value:")
```

**After:**
```python
from codeinsight.core.theme_gemini import gemini_console
user_input = gemini_console.prompt("Enter value:")
```

### Replace Old Panels
**Before:**
```python
from rich.panel import Panel
console.print(Panel("Success!", style="green"))
```

**After:**
```python
gemini_console.success("Success!")
```

---

## Architecture

### File Structure
```
codeinsight/
├── core/
│   ├── theme_gemini.py      # Gemini UI implementation
│   ├── interactive_ui.py    # UI helpers using Gemini console
│   ├── theme.py             # Legacy theme (backward compat)
│   └── renderer.py          # Legacy renderer
├── cli.py                   # Main CLI using Gemini UI
└── __main__.py              # Entry point
```

### Key Components

**GeminiConsole Class** (`theme_gemini.py`)
- Main UI component wrapper
- Wraps Rich Console with Gemini theme
- Provides animated UI methods

**Key Methods**:
- `print_banner()` - Animated banner
- `prompt()` - Simple blocking prompt
- `prompt_dynamic()` - Animated prompt with suggestions
- `success/warning/error/info()` - Styled message panels
- `section()` - Content sections
- `code_block()` - Syntax highlighted code
- `progress()` - Progress bar factory

---

## Responsive Design

The Gemini UI adapts to terminal width:

- **Wide terminals**: Full banner and panels
- **Narrow terminals**: Compact layouts (auto-handled by Rich)

To test different widths:
```bash
# Resize terminal window and run
python demo_gemini_ui.py
```

---

## Performance

- **Animation FPS**: 8-12 fps (configurable)
- **Cursor animation**: 2.5 Hz (0.4s sleep)
- **Progress updates**: 10-20 fps
- **No blocking operations** in UI code

All animations use `Rich.Live` for efficient, flicker-free updates.

---

## Dependencies

The Gemini UI uses only standard Rich features:
- `rich.console.Console`
- `rich.theme.Theme`
- `rich.live.Live`
- `rich.panel.Panel`
- `rich.text.Text`
- `rich.progress.Progress`
- `rich.syntax.Syntax`

**No additional dependencies required!**

---

## Troubleshooting

### Banner not animating
- Check terminal supports ANSI colors
- Disable animation: `gemini_console.print_banner(animate=False)`

### Cursor not visible
- Some terminals may not render Unicode `▌` well
- Edit `theme_gemini.py` to use `|` instead

### Colors look wrong
- Verify terminal supports 256-color mode
- Try different color scheme in `GEMINI_THEME`

### Slow performance
- Reduce animation FPS in `Live(refresh_per_second=4)`
- Disable pulse effect: `print_banner(pulse=False)`

---

## Future Enhancements

Possible additions (not yet implemented):

1. **Full Prompt Toolkit Integration**
   - Real-time inline completions
   - Cursor position control
   - Multi-line editing

2. **Sound Effects** (optional)
   - Terminal bell on completion
   - Error sounds

3. **Themes Selector**
   - Switch between Gemini/Classic/Minimal themes
   - Save preference

4. **Advanced Animations**
   - Bounce effects for panels
   - Fade transitions
   - Particle effects (ASCII art)

---

## Contributing

To extend the Gemini UI:

1. **Add new message types**:
   ```python
   def custom_panel(self, message: str):
       panel = Panel(Text(message), border_style="blue")
       self.console.print(panel)
   ```

2. **Create new animations**:
   ```python
   with Live(...) as live:
       for frame in animation_frames:
           live.update(frame)
           time.sleep(delay)
   ```

3. **Add new themes**:
   - Create `CUSTOM_THEME` in `theme_gemini.py`
   - Initialize: `Console(theme=CUSTOM_THEME)`

---

## Examples

See `demo_gemini_ui.py` for complete examples of all features.

Run specific demos:
```python
from codeinsight.core.theme_gemini import gemini_console

# Just the banner
gemini_console.print_banner(animate=True, pulse=True)

# Just a success message
gemini_console.success("It works!")

# Just code highlighting
gemini_console.code_block("print('Hello!')", "python")
```

---

## License

Same as CodeInsight project license.

## Support

For issues or questions:
- Check the demo: `python demo_gemini_ui.py`
- Review this guide
- Inspect `core/theme_gemini.py` source

---

**Enjoy your Gemini-themed CLI! ✨🚀**
