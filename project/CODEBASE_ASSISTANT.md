# 🧠 CodeInsight - Your Dynamic Codebase Assistant

## Overview

CodeInsight is an AI-powered codebase assistant that helps you understand and navigate any project directory. It indexes your codebase, creates semantic embeddings, and lets you search through code using natural language queries.

---

## 🚀 Key Features

### 1. **Dynamic Project Indexing**
Index any project directory to make it searchable with AI-powered semantic search.

### 2. **Multi-Project Support**
Work with multiple projects simultaneously, switch between them easily.

### 3. **Intelligent Code Search**
Search using natural language queries, not just keywords.

### 4. **Beautiful Gemini UI**
Enjoy a modern, animated terminal interface with syntax highlighting.

### 5. **Privacy-First**
All indexing happens locally. Your code never leaves your machine.

---

## 📖 Quick Start

### Index Your First Project

```bash
# Index the current directory
codeinsight index .

# Index a specific project
codeinsight index /path/to/your/project

# Force reindexing
codeinsight index . --force
```

### Set Active Project

```bash
# Set the project you want to work with
codeinsight set-project /path/to/your/project
```

### Search Your Code

```bash
# Search in the active project
codeinsight search "authentication logic"

# Search in a specific project
codeinsight search "React components" -p /path/to/project
```

### List Projects

```bash
# See all indexed projects
codeinsight projects
```

---

## 💻 Interactive Mode

For the best experience, use interactive mode:

```bash
codeinsight -i
```

### Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `index <path>` | Index a project directory | `index .` |
| `/index <path>` | Index a project directory | `/index ~/myapp` |
| `search <query>` | Search in current project | `search "API endpoints"` |
| `/search <query>` | Search in current project | `/search database models` |
| `projects` | List all indexed projects | `projects` |
| `/projects` | List all indexed projects | `/projects` |
| `set-project <path>` | Set active project | `set-project ~/myapp` |
| `/set-project <path>` | Set active project | `/set-project D:\code\app` |
| `help` | Show all commands | `help` |
| `exit` | Exit interactive mode | `exit` |

---

## 🎯 Use Cases

### 1. **Onboarding to New Projects**
```bash
# Index the new codebase
codeinsight index /path/to/new/project

# Set as active
codeinsight set-project /path/to/new/project

# Search for key components
codeinsight search "main application entry point"
codeinsight search "database configuration"
codeinsight search "authentication system"
```

### 2. **Code Review**
```bash
# Search for specific functionality
codeinsight search "payment processing logic"

# Find error handling
codeinsight search "exception handling"

# Locate tests
codeinsight search "unit tests for user service"
```

### 3. **Refactoring**
```bash
# Find all usages of a pattern
codeinsight search "deprecated API calls"

# Locate similar code
codeinsight search "duplicate validation logic"
```

### 4. **Documentation**
```bash
# Find documented code
codeinsight search "API documentation comments"

# Locate examples
codeinsight search "usage examples"
```

---

## 🔧 How It Works

### 1. **File Scanning**
CodeInsight scans your project directory and identifies relevant code files:
- **Supported**: `.py`, `.js`, `.ts`, `.jsx`, `.tsx`, `.java`, `.cpp`, `.go`, `.rs`, and more
- **Ignored**: `node_modules`, `__pycache__`, `.git`, `venv`, build directories

### 2. **Text Chunking**
Large files are split into manageable chunks (max 500 tokens) while preserving context.

### 3. **Embedding Creation**
Each chunk is converted to a TF-IDF vector for semantic search.

### 4. **Indexed Storage**
All data is stored locally in `data/db/projects/`:
```
data/db/projects/
  └── <project-id>/
      ├── metadata.json     # Project info
      ├── chunks.json       # Code chunks
      ├── vectorizer.pkl    # TF-IDF model
      └── embeddings.npy    # Vector embeddings
```

### 5. **Semantic Search**
When you search, your query is vectorized and compared against all chunks using cosine similarity.

---

## 📊 Example Session

```bash
$ codeinsight -i

╔════════════════════════════════════════════╗
║   _____ _____ _____ _____ _____ _____ _   ║
║  |     |     |   __|     |   | |   __|_|  ║
║  |   --|  |  |   __|  |  | | | |__   | |  ║
║  |_____|_____|_____|_____|_|___|_____|_|  ║
║                                            ║
║        CodeInsight • CLI                   ║
╚════════════════════════════════════════════╝

v1.0.0 • Your local-first, privacy-focused AI developer assistant

❯ You › index .

Indexing project: D:\myproject

[Scanning project files...]

╭─────────── Indexing Complete ───────────╮
│ 📁 Total Files    127                   │
│ 📄 Total Chunks    423                  │
│ 🏷️  File Types    .py, .js, .ts, .json  │
│ 🆔 Project ID     a3b5c7d9ef12         │
╰─────────────────────────────────────────╯

❯ You › search "user authentication"

Searching in: myproject
Query: user authentication

╭─ 1. src/auth/login.py (score: 0.847) ─╮
│                                        │
│  def authenticate_user(username, pwd): │
│      """Authenticate user credentials  │
│      and return JWT token."""          │
│      user = User.query.filter_by(      │
│          username=username             │
│      ).first()                         │
│      ...                               │
╰────────────────────────────────────────╯

╭─ 2. src/middleware/auth.py (score: 0.782) ─╮
│                                             │
│  class AuthMiddleware:                      │
│      """JWT token validation middleware"""  │
│      def __init__(self, app):               │
│          self.app = app                     │
│          self.secret_key = config.SECRET    │
│      ...                                    │
╰─────────────────────────────────────────────╯

❯ You › projects

╭─────────── Indexed Projects ───────────╮
│ Status  Path            Files  Chunks  │
│ ✦ Active D:\myproject  127    423     │
│          D:\otherapp   45     156     │
╰────────────────────────────────────────╯

❯ You › exit

👋 Goodbye! Thanks for using CodeInsight
```

---

## 🎨 Gemini UI Features

- **Animated Banner**: Eye-catching startup animation
- **Syntax Highlighting**: Code results with proper syntax coloring
- **Progress Indicators**: Live status updates during indexing
- **Relevance Scores**: See how well each result matches your query
- **File Context**: Know which file and chunk each result comes from
- **Responsive Layout**: Adapts to your terminal size

---

## ⚙️ Configuration

### Project Settings

Projects are configured in `~/.codeinsight/configs/docs_sources.yaml`:

```yaml
settings:
  current_project: /path/to/active/project
  project_paths:
    - /path/to/project1
    - /path/to/project2
```

### Supported File Types

The indexer supports 30+ file types including:

**Programming Languages**:
- Python (`.py`)
- JavaScript/TypeScript (`.js`, `.jsx`, `.ts`, `.tsx`)
- Java (`.java`)
- C/C++ (`.c`, `.cpp`, `.h`, `.hpp`)
- C# (`.cs`)
- Go (`.go`)
- Rust (`.rs`)
- Ruby (`.rb`)
- PHP (`.php`)
- Swift (`.swift`)
- Kotlin (`.kt`)

**Web**:
- HTML (`.html`)
- CSS/SCSS (`.css`, `.scss`, `.sass`)
- Vue (`.vue`)
- Svelte (`.svelte`)

**Config/Data**:
- JSON (`.json`)
- YAML (`.yaml`, `.yml`)
- TOML (`.toml`)
- XML (`.xml`)

**Documentation**:
- Markdown (`.md`)
- Text (`.txt`)
- reStructuredText (`.rst`)

---

## 🚫 Excluded Directories

The following directories are automatically excluded from indexing:

- `node_modules/`
- `__pycache__/`
- `.git/`
- `venv/`, `env/`, `virtualenv/`
- `build/`, `dist/`, `target/`, `out/`, `bin/`
- `.idea/`, `.vscode/`, `.vs/`
- `coverage/`, `.pytest_cache/`, `.mypy_cache/`
- `vendor/`, `packages/`

---

## 📈 Performance

### Indexing Speed
- **Small projects** (< 50 files): ~2-5 seconds
- **Medium projects** (50-200 files): ~5-15 seconds
- **Large projects** (200-1000 files): ~15-60 seconds

### Search Speed
- **Query processing**: < 100ms
- **Results display**: Instant

### Storage
- **Per project**: ~5-20 MB (depends on size)
- **Embeddings**: ~10 KB per chunk

---

## 🔐 Privacy & Security

✅ **100% Local Processing**: All indexing happens on your machine
✅ **No Cloud Uploads**: Your code never leaves your computer
✅ **No API Calls**: No external services involved
✅ **Open Source**: Inspect the code yourself

---

## 🐛 Troubleshooting

### Project Not Found
```bash
# Make sure the path exists and is a directory
ls -la /path/to/project

# Use absolute paths
codeinsight index /absolute/path/to/project
```

### No Results in Search
```bash
# Check if project is indexed
codeinsight projects

# Reindex if needed
codeinsight index /path/to/project --force

# Make sure project is set as active
codeinsight set-project /path/to/project
```

### Indexing Takes Too Long
```bash
# Check project size
du -sh /path/to/project

# Exclude large directories by moving them to .gitignore naming
# Or use smaller project subsets
```

---

## 🎯 Best Practices

1. **Index after major changes**: Reindex when you add many new files
2. **Use specific queries**: "authentication logic" > "auth"
3. **Set active project**: Always set the project you're working on
4. **Clean old indexes**: Remove projects you no longer need
5. **Use interactive mode**: Better experience with real-time feedback

---

## 🚀 Next Steps

1. **Index your main project**: `codeinsight index ~/myproject`
2. **Try searching**: `codeinsight search "your query"`
3. **Explore interactive mode**: `codeinsight -i`
4. **Read more docs**: Check out `GEMINI_UI_FINAL.md` for UI features

---

## 📚 Related Documentation

- [Gemini UI Guide](./GEMINI_UI_FINAL.md)
- [CLI Commands](./README.md)
- [Configuration](./GEMINI_UI_GUIDE.md)

---

**Built with ❤️ for developers who value privacy and local-first tools**
