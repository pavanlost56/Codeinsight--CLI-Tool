# 🌟 Gemini UI Quick Reference

## One-Liners

```python
from codeinsight.core.theme_gemini import gemini_console

# Banner
gemini_console.print_banner(animate=True, pulse=True)

# Messages
gemini_console.success("✓ Done!")
gemini_console.warning("⚠ Warning")
gemini_console.error("✗ Error")
gemini_console.info("ℹ Info")

# Prompt
answer = gemini_console.prompt("Question: ")
answer = gemini_console.prompt_dynamic(placeholder="Ask...", history=[])

# Code
gemini_console.code_block("print('hi')", "python")

# Section
gemini_console.section("Title", "Content here...")

# Progress
with gemini_console.progress(100) as p:
    task = p.add_task("Working...", total=100)
    p.update(task, advance=50)
```

## CLI Commands

```bash
# Interactive mode
codeinsight -i

# Test Gemini UI
codeinsight test

# Show frameworks
codeinsight frameworks

# Update docs
codeinsight update react

# Demo
python demo_gemini_ui.py
```

## Color Codes

- `bright_cyan` - Primary accent
- `magenta` - Secondary accent  
- `bright_green` - Success
- `yellow` - Warning
- `red` - Error
- `grey70` - Dim text

## Markup Examples

```python
# Bold cyan
"[bold bright_cyan]Text[/bold bright_cyan]"

# Italic magenta
"[magenta italic]Text[/magenta italic]"

# Dim text
"[dim]Text[/dim]"

# Combined
"[bold bright_cyan]Main[/bold bright_cyan] [dim]detail[/dim]"
```
