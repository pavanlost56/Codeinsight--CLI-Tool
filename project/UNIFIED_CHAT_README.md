# 🧠 CodeInsight v2.0 — Unified Chat CLI

**Local-first AI Developer Assistant with Gemini-style Interface**

CodeInsight v2.0 transforms your terminal into a beautiful, interactive AI chat experience. Ask anything—from complex code questions to general topics—all in one unified interface powered by local models via Ollama.

---

## ✨ Features

- 🎨 **Modern UI** — Animated typing effects with Catppuccin themes (Frappe, Mocha, Macchiato)
- 🧩 **Unified Chat** — No subcommands needed, just type naturally
- 🔄 **Dynamic Model Switching** — Change AI models on-the-fly with `/model`
- 🌈 **Theme Customization** — Switch between beautiful color schemes with `/theme`
- 💾 **Session Persistence** — Saves your model & theme preferences
- ⚡ **Streaming Responses** — Real-time token-by-token display
- 🔐 **100% Local** — All models run on your machine via Ollama
- 🧰 **Extensible** — Easy to add new slash commands

---

## 🚀 Quick Start

### Prerequisites

1. **Install Ollama**: [ollama.ai](https://ollama.ai)
2. **Pull a model**:
   ```bash
   ollama pull llama3:8b
   # or
   ollama pull mistral:latest
   ```
3. **Start Ollama server**:
   ```bash
   ollama serve
   ```

### Installation

```bash
cd project
pip install -r requirements.txt
pip install -e .
```

### Launch CodeInsight

Simply run:

```bash
codeinsight
```

**That's it!** You'll see the animated banner and can start chatting immediately.

---

## 💬 Usage

### Basic Chat

Just type your question naturally:

```
Tron › how do I create a FastAPI endpoint?

🪄 CodeInsight:
Here's how to create a basic FastAPI endpoint...

[streaming response appears here]
```

### Slash Commands

Use special commands to control the session:

| Command | Description |
|---------|-------------|
| `/model <name>` | Switch to a different AI model |
| `/model` | Show current model and available models |
| `/theme <name>` | Change UI theme (frappe, mocha, macchiato) |
| `/theme` | Show current theme options |
| `/clear` | Clear the screen |
| `/history` | Show conversation history count |
| `/reset` | Clear conversation history |
| `/status` | Show connection and system status |
| `/help` | Display all available commands |
| `/exit` or `/quit` | Exit CodeInsight |

### Example Session

```
pavan@TronDeveloper ~ ❯ codeinsight

🧠 CodeInsight v2.0 — Local-first AI Dev Assistant
────────────────────────────────────────────────────────────
Theme: Catppuccin-Frappe | Model: llama3:8b
Type anything or use commands:
  /model <name>  – change active model
  /theme <name>  – switch UI theme
  /clear         – clear chat
  /help          – show all commands
  /exit          – quit session
────────────────────────────────────────────────────────────

Tron › explain async/await in Python

🪄 CodeInsight:
async/await is Python's syntax for asynchronous programming...
[response continues...]
────────────────────────────────────────────────────────────

Tron › /model mistral
✅ Model switched → mistral:latest
────────────────────────────────────────────────────────────

Tron › /theme mocha
✅ Theme switched → mocha
────────────────────────────────────────────────────────────

Tron › now summarize project/codeinsight/core/agent.py

🪄 CodeInsight:
This file defines the reasoning agent...
[response continues...]
────────────────────────────────────────────────────────────

Tron › /exit
👋 Thanks for using CodeInsight!
```

---

## 🎨 Themes

CodeInsight includes three beautiful Catppuccin themes:

### Frappe (Default)
Warm, soft purple and blue tones — perfect for long coding sessions.

### Mocha
Deep, dark palette with vibrant accents — ideal for low-light environments.

### Macchiato
Balanced mid-tone theme — great for all-day use.

**Switch themes anytime:**
```
/theme mocha
```

Your preference is automatically saved for future sessions.

---

## 🤖 Model Management

### View Available Models

```
Tron › /model

ℹ️  Current model: llama3:8b

Available models:
  ● llama3:8b
  ○ mistral:latest
  ○ codellama:13b
  ○ phi3:medium
```

### Switch Models

```
Tron › /model mistral
✅ Model switched → mistral:latest
```

CodeInsight automatically:
- Finds exact matches
- Tries with `:latest` suffix
- Performs partial matching

Your model preference is saved automatically.

---

## ⚙️ Advanced Options

### Command-Line Arguments

```bash
# Specify model at startup
codeinsight --model mistral:latest

# Start with specific theme
codeinsight --theme mocha

# Use custom Ollama URL
codeinsight --url http://192.168.1.100:11434

# Show version
codeinsight --version

# Show help
codeinsight --help
```

### Configuration

Settings are stored in:
```
~/.codeinsight/
├── chat_history.txt      # Prompt history
└── configs/
    └── docs_sources.yaml # Settings (model, theme)
```

---

## 🛠️ Architecture

```
codeinsight/
├── cli_v2.py           # New unified entry point
├── shell.py            # Interactive UI loop
├── core/
│   ├── llm_adapter.py  # Async Ollama communication
│   ├── router.py       # Slash command routing
│   ├── themes.py       # Catppuccin color palettes
│   └── configuration.py # Settings persistence
```

### Key Components

**shell.py** — Main interactive loop using prompt_toolkit for input and Rich for output. Handles async streaming and animations.

**llm_adapter.py** — Async adapter for Ollama REST API. Manages conversation history and streaming responses.

**router.py** — Command router for slash commands. Handles /model, /theme, /clear, etc.

**themes.py** — Catppuccin theme definitions with Rich color mappings.

---

## 🔧 Troubleshooting

### Ollama Not Connected

```
⚠️  Warning: Cannot connect to Ollama at http://localhost:11434
Please make sure Ollama is running:
  → ollama serve
```

**Solution**: Start Ollama in a separate terminal:
```bash
ollama serve
```

### Model Not Found

```
❌ Model 'gpt4' not found
💡 Use /model to see available models
```

**Solution**: Pull the model first:
```bash
ollama pull llama3:8b
```

### Import Errors

```
ModuleNotFoundError: No module named 'prompt_toolkit'
```

**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

---

## 📦 Dependencies

- `prompt_toolkit>=3.0.0` — Interactive input with history
- `rich>=13.0.0` — Beautiful terminal output
- `aiohttp>=3.9.0` — Async HTTP for streaming
- `typer>=0.9.0` — Modern CLI framework
- `click>=8.0.0` — Command-line interface
- `requests>=2.28.0` — HTTP requests

---

## 🎯 Roadmap

- [ ] RAG integration for codebase queries
- [ ] Multi-turn conversation with context
- [ ] Code syntax highlighting in responses
- [ ] Export chat history to markdown
- [ ] Custom slash command plugins
- [ ] Web search integration
- [ ] GitHub repo analysis

---

## 🤝 Contributing

We welcome contributions! Areas to improve:

1. **New Themes** — Add more color schemes in `core/themes.py`
2. **Slash Commands** — Extend `core/router.py` with new commands
3. **LLM Backends** — Support for LM Studio, LocalAI, etc.
4. **UI Enhancements** — Better animations, loading indicators

---

## 📄 License

MIT License — See LICENSE file for details.

---

## 💡 Tips

1. **Use Tab Completion** — Type part of a previous command and press Tab
2. **Ctrl+R** — Search command history
3. **Ctrl+C** — Cancel current input (doesn't exit)
4. **Ctrl+D or /exit** — Quit CodeInsight
5. **Long Responses** — The UI automatically handles multi-paragraph responses with markdown formatting

---

## 🔥 Why CodeInsight v2.0?

Unlike ChatGPT or cloud services:

✅ **100% Private** — All data stays local  
✅ **No API Costs** — Use free open-source models  
✅ **Offline Capable** — Works without internet  
✅ **Customizable** — Full control over models and themes  
✅ **Developer-First** — Built for coding workflows  

---

**Enjoy your new unified chat experience! 🚀**

For issues or feature requests, please open a GitHub issue.
