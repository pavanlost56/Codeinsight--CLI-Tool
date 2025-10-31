# CodeInsight CLI - Gemini-Style AI Developer Assistant

A beautiful, animated CLI tool inspired by Google's Gemini CLI, designed for local-first AI development assistance.

## ✨ Features

### 🎨 Gemini CLI-Inspired Design
- **Animated Banner**: Responsive ASCII art with gradient colors
- **Smooth Animations**: Breathing cursor, pulsing effects, and transitions
- **Rich UI Components**: Panels, progress bars, and status indicators
- **Color-Coded Interface**: Consistent color scheme matching Gemini CLI

### 🚀 Single Command Usage
```bash
# Interactive mode (like 'gemini')
codeinsight

# Direct query (like 'gemini "explain this code"')
codeinsight "How do I implement authentication?"

# With options
codeinsight -p "Show me React best practices" --output-format json
```

### 🎯 Key Capabilities
- **Interactive Mode**: Chat-like interface with command history
- **Slash Commands**: `/help`, `/status`, `/projects`, `/index`, `/search`
- **Direct Prompts**: Non-interactive mode for scripting
- **Multiple Output Formats**: Text, JSON, and streaming JSON
- **Project Management**: Index and search codebases
- **Framework Support**: React, Vue, Next.js, TypeScript, and more

## 🎨 UI Enhancements

### Animated Banner
- Responsive sizing based on terminal width
- Gradient color cycling animation
- Brand name prominently displayed
- Subtitle with version and capabilities

### Enhanced Prompts
- Breathing cursor animation
- Contextual suggestions based on history
- Gradient border effects
- Real-time input feedback

### Rich Components
- **Panels**: Gradient borders and proper spacing
- **Progress Bars**: Animated spinners and completion indicators
- **Tables**: Clean data presentation
- **Status Indicators**: Color-coded system status

## 🛠️ Installation

### From Source
```bash
cd project
pip install -e .
```

### Direct Usage
```bash
python codeinsight.py
```

## 📖 Usage Examples

### Interactive Mode
```bash
codeinsight
# Shows animated banner and starts interactive session
# Type questions or use slash commands
```

### Direct Queries
```bash
codeinsight "How do I implement error handling in React?"
codeinsight "Show me TypeScript best practices"
codeinsight "What are the performance implications of this code?"
```

### Slash Commands
```
/help          # Show all available commands
/status        # Display system status
/projects      # List indexed projects
/index <path>  # Index a project directory
/search <query> # Search in current project
```

### Scripting Mode
```bash
# JSON output for automation
codeinsight -p "Explain this code" --output-format json

# Streaming output for real-time processing
codeinsight -p "Run tests and deploy" --output-format stream-json
```

## 🎨 Color Scheme

The CLI uses Gemini CLI's official color palette:
- **Primary Blue**: `#89B4FA` - Main brand color
- **Accent Purple**: `#CBA6F7` - Secondary highlights
- **Success Green**: `#A6E3A1` - Success states
- **Warning Yellow**: `#F9E2AF` - Warnings and tips
- **Error Red**: `#F38BA8` - Error states
- **Highlight Cyan**: `#89DCEB` - Code and highlights
- **Muted Gray**: `#6C7086` - Secondary text

## 🔧 Configuration

The CLI automatically detects terminal width and adjusts:
- **Wide terminals (80+ chars)**: Full banner with complete branding
- **Medium terminals (60+ chars)**: Compact banner
- **Narrow terminals (<60 chars)**: Minimal banner

## 🚀 Advanced Features

### Project Indexing
```bash
codeinsight /index /path/to/project
codeinsight /projects
codeinsight /search "authentication"
```

### Framework Integration
```bash
codeinsight /frameworks
codeinsight /update react
```

### System Status
```bash
codeinsight /status
# Shows real-time system metrics and AI service status
```

## 🎯 Comparison with Gemini CLI

| Feature | Gemini CLI | CodeInsight CLI |
|---------|------------|-----------------|
| Single Command | ✅ `gemini` | ✅ `codeinsight` |
| Interactive Mode | ✅ | ✅ |
| Direct Queries | ✅ | ✅ |
| Animated Banner | ✅ | ✅ |
| Slash Commands | ✅ | ✅ |
| JSON Output | ✅ | ✅ |
| Local AI | ❌ | ✅ |
| Privacy-First | ❌ | ✅ |

## 🔮 Future Enhancements

- **Real AI Integration**: Connect to Ollama or other local AI models
- **Code Analysis**: Advanced codebase understanding and suggestions
- **Plugin System**: Extensible architecture for custom tools
- **IDE Integration**: VS Code extension and other IDE support
- **Team Features**: Collaborative development tools

## 📝 Development

### Running Tests
```bash
python -m pytest tests/
```

### Development Mode
```bash
python codeinsight.py --version
python codeinsight.py test
```

## 🤝 Contributing

We welcome contributions! The CLI is designed to be:
- **Extensible**: Easy to add new commands and features
- **Maintainable**: Clean, documented code structure
- **User-Friendly**: Consistent with Gemini CLI UX patterns

## 📄 License

MIT License - Feel free to use and modify for your projects.

---

**CodeInsight CLI** - Bringing the power of Gemini CLI to local AI development! 🚀
