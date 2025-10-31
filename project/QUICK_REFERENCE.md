# 📋 CodeInsight v2.0 — Quick Reference Card

**One-page guide to get started fast!**

---

## 🚀 Launch

```bash
codeinsight
```

That's it! The interactive chat starts immediately.

---

## 💬 Basic Usage

Just type naturally:

```
Tron › how do I create a FastAPI endpoint?
Tron › explain async/await in Python
Tron › summarize this code: [paste code]
```

---

## 🎮 Slash Commands

| Command | Action | Example |
|---------|--------|---------|
| `/model <name>` | Switch AI model | `/model mistral` |
| `/model` | List models | `/model` |
| `/theme <name>` | Change theme | `/theme mocha` |
| `/theme` | List themes | `/theme` |
| `/clear` | Clear screen | `/clear` |
| `/history` | Show history | `/history` |
| `/reset` | Clear conversation | `/reset` |
| `/status` | System info | `/status` |
| `/help` | Show help | `/help` |
| `/exit` | Quit | `/exit` or `/quit` |

---

## 🎨 Themes

```
/theme frappe     # Default: warm purple/blue
/theme mocha      # Dark: deep blacks
/theme macchiato  # Balanced: mid-tones
```

---

## 🤖 Models

### Switch Models
```
/model mistral       # Fast, lightweight
/model codellama     # Best for code
/model llama3:70b    # Most capable (needs RAM)
```

### List Available
```
/model
```

---

## ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `Tab` | Auto-complete from history |
| `Ctrl+R` | Search command history |
| `Ctrl+C` | Cancel current input |
| `Ctrl+D` | Exit CodeInsight |
| `↑/↓` | Navigate history |

---

## 🛠️ Installation

```bash
# 1. Install Ollama
winget install Ollama.Ollama

# 2. Start Ollama
ollama serve

# 3. Pull models
ollama pull llama3:8b
ollama pull mistral

# 4. Install CodeInsight
cd project
pip install -r requirements.txt
pip install -e .

# 5. Launch
codeinsight
```

---

## 🐛 Troubleshooting

### Cannot connect to Ollama
```bash
# Start Ollama
ollama serve
```

### Model not found
```bash
# Pull the model
ollama pull llama3:8b
```

### Import errors
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

---

## 📊 System Status

```
Tron › /status

System Status

Connection: ✓ Connected
Model: llama3:8b
Theme: frappe
Available models: 3
Conversation turns: 5
```

---

## 💡 Tips

1. **Start simple** — Just type your question naturally
2. **Use context** — The AI remembers your conversation
3. **Try models** — Different models have different strengths
4. **Pick a theme** — Choose colors you like
5. **Use Tab** — Auto-complete saves typing
6. **Check status** — Use `/status` to verify connection

---

## 🎯 Example Session

```
# Start
$ codeinsight

🧠 CodeInsight v2.0
────────────────────────────────────
Theme: frappe | Model: llama3:8b

# Ask question
Tron › explain FastAPI routing
[AI responds with explanation]

# Follow-up (uses context)
Tron › show me an example
[AI provides FastAPI example]

# Switch model
Tron › /model mistral
✅ Model switched → mistral:latest

# Change theme
Tron › /theme mocha
✅ Theme switched → mocha

# Exit
Tron › /exit
👋 Thanks for using CodeInsight!
```

---

## 📚 More Help

- Full docs: `UNIFIED_CHAT_README.md`
- Quick setup: `QUICK_SETUP.md`
- In-app: `/help`
- Status: `/status`

---

## 🎨 Theme Preview

**Frappe** (Default)
- Warm, soft colors
- Best for: Long sessions

**Mocha** (Dark)
- Deep, vibrant colors
- Best for: Night coding

**Macchiato** (Balanced)
- Medium contrast
- Best for: All day

---

## 🔒 Privacy

✅ 100% Local — All data stays on your machine
✅ No Cloud — No internet required (except model download)
✅ No Tracking — Zero telemetry
✅ Open Source — Full transparency

---

## ⚡ Performance

- **Streaming** — Responses appear in real-time
- **Fast** — Local inference, no network delay
- **Efficient** — Async architecture, smooth UI

---

## 🎓 Command Cheat Sheet

```bash
# Start
codeinsight

# Inside chat
/model          # List/switch models
/theme          # List/switch themes
/clear          # Clear screen
/history        # Show history
/reset          # Clear conversation
/status         # System info
/help           # Show help
/exit           # Quit
```

---

## 📞 Quick Support

**Can't connect?**
→ Run `ollama serve`

**Model error?**
→ Run `ollama pull llama3:8b`

**Import error?**
→ Run `pip install -r requirements.txt`

**Need help?**
→ Type `/help` in chat

---

**That's all you need to get started! 🚀**

**Launch now:** `codeinsight`
