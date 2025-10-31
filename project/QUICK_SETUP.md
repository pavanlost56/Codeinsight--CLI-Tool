# 🚀 CodeInsight v2.0 — Quick Setup Guide

Get up and running with Gemini-style unified chat in 5 minutes!

---

## Step 1: Install Ollama

### Windows
```powershell
# Download installer from https://ollama.ai
# Or use winget:
winget install Ollama.Ollama
```

### macOS
```bash
brew install ollama
```

### Linux
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

---

## Step 2: Start Ollama & Pull Models

```bash
# Start Ollama server (in a separate terminal)
ollama serve

# Pull recommended models
ollama pull llama3:8b
ollama pull mistral:latest
ollama pull codellama:13b

# Verify models
ollama list
```

---

## Step 3: Install CodeInsight

```bash
# Navigate to project
cd D:\Codeinsight\project

# Install dependencies
pip install -r requirements.txt

# Install CodeInsight
pip install -e .
```

---

## Step 4: Launch!

```bash
codeinsight
```

You should see:

```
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

Tron › 
```

---

## ✅ Verification

Test your setup:

```
Tron › /status

System Status

Connection: ✓ Connected
Model: llama3:8b
Theme: frappe
Available models: 3
Conversation turns: 0
```

---

## 🎨 Customize Your Experience

### Try Different Themes

```
/theme mocha     # Dark theme
/theme macchiato # Balanced theme
/theme frappe    # Default warm theme
```

### Switch Models

```
/model mistral   # Faster, lighter model
/model codellama # Best for code generation
```

---

## 🐛 Troubleshooting

### "Cannot connect to Ollama"

Make sure Ollama is running:
```bash
# Check if running
curl http://localhost:11434/api/version

# Start if not running
ollama serve
```

### "Model not found"

Pull the model first:
```bash
ollama pull llama3:8b
```

### Import errors

Reinstall dependencies:
```bash
pip install -r requirements.txt --force-reinstall
```

---

## 🔥 Pro Tips

1. **Start Ollama automatically** (Windows):
   - Add to Startup folder: `shell:startup`
   - Create shortcut to `ollama serve`

2. **Use better models**:
   ```bash
   ollama pull llama3:70b    # Much smarter (needs 40GB RAM)
   ollama pull mixtral:8x7b  # Great balance
   ```

3. **Keyboard shortcuts**:
   - `Tab` — Auto-complete from history
   - `Ctrl+R` — Search history
   - `Ctrl+C` — Cancel input
   - `Ctrl+D` — Exit

---

## 📱 Next Steps

1. **Read full docs**: `UNIFIED_CHAT_README.md`
2. **Try slash commands**: Type `/help` in chat
3. **Customize themes**: Edit `codeinsight/core/themes.py`
4. **Add commands**: Extend `codeinsight/core/router.py`

---

**You're all set! Enjoy CodeInsight v2.0! 🎉**
