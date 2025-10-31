# 🤖 CodeInsight AI Mode - Your Intelligent Coding Assistant

## ✨ What is AI Mode?

AI Mode is an interactive chat interface where you can ask **ANY** coding question and get intelligent answers powered by:
- 🧠 **Local LLM (Ollama)** - Privacy-first AI responses
- 📂 **Your Codebase Context** - Searches your indexed project for relevant code
- 💡 **Smart Answers** - Combines general programming knowledge with your specific code

---

## 🚀 Quick Start

### Launch AI Mode

```bash
codeinsight ai -i
```

That's it! You'll see:
- Animated Gemini banner
- AI assistant status
- Your current project (if indexed)
- Interactive prompt ready for questions

---

## 💬 How to Use

### Ask Any Coding Question

```
❯ You › How do I create a React component?

❯ You › What's the difference between let and const?

❯ You › How to handle async/await errors?

❯ You › Explain Python decorators with examples

❯ You › How do I use useState in React?
```

### Get Codebase-Specific Answers

If you have an indexed project:

```
❯ You › How does authentication work in this project?

❯ You › Where is the database connection configured?

❯ You › Show me examples of API endpoints in this code

❯ You › How is error handling implemented here?
```

---

## 🎯 Features

### 1. **General Coding Help**
Ask about any programming concept, language, or framework:
- Language syntax (Python, JavaScript, TypeScript, etc.)
- Framework usage (React, Vue, Angular, Django, etc.)
- Best practices and patterns
- Algorithm explanations
- Debugging tips

### 2. **Context-Aware Answers**
When a project is indexed, you get:
- Answers that reference YOUR code
- File locations in your project
- Relevance scores showing how well code matches
- Direct code examples from your codebase

### 3. **Beautiful UI**
- Syntax-highlighted code blocks
- Markdown formatting
- Color-coded panels
- Source file references
- Progress indicators

### 4. **Commands in AI Mode**

| Command | Description |
|---------|-------------|
| `help` | Show available commands |
| `index <path>` | Index a project directory |
| `set-project <path>` | Set current active project |
| `exit`, `quit`, `q` | Exit AI mode |
| *any question* | Ask anything! |

---

## 📖 Example Session

```bash
$ codeinsight ai -i

╔════════════════════════════════════╗
║     CodeInsight AI Assistant       ║
╚════════════════════════════════════╝

╭──────── AI Assistant Status ────────╮
│ 🤖 AI Mode      ✓ Active            │
│ 🧠 LLM (Ollama) ✓ Ready             │
│ 📂 Current      D:\myproject        │
│ 💡 Context-Aware ✓ Yes              │
╰─────────────────────────────────────╯

✨ AI mode started • Ask me anything about coding!

❯ You › How do I use async/await in JavaScript?

✦ CodeInsight AI ›

[Analyzing and generating answer...]

╭─────────── AI Response ────────────╮
│                                    │
│ # Async/Await in JavaScript        │
│                                    │
│ Async/await is syntactic sugar     │
│ for working with Promises...       │
│                                    │
│ ```javascript                      │
│ async function fetchData() {       │
│   try {                            │
│     const response = await         │
│       fetch('api/data');           │
│     const data = await             │
│       response.json();             │
│     return data;                   │
│   } catch (error) {                │
│     console.error(error);          │
│   }                                │
│ }                                  │
│ ```                                │
│                                    │
│ Key points:                        │
│ 1. `async` declares function       │
│ 2. `await` pauses execution        │
│ 3. Always use try/catch            │
╰────────────────────────────────────╯

💡 No relevant code found in your project for this question


❯ You › How is authentication implemented here?

✦ CodeInsight AI ›

[Analyzing codebase and generating answer...]

╭─────────── AI Response ────────────╮
│                                    │
│ # Authentication in Your Project   │
│                                    │
│ Based on your codebase, auth is    │
│ implemented using JWT tokens:      │
│                                    │
│ ```python                          │
│ def authenticate_user(username):   │
│     user = User.query.filter_by(   │
│         username=username          │
│     ).first()                      │
│     token = generate_jwt(user.id)  │
│     return token                   │
│ ```                                │
│                                    │
│ The JWT token is validated in      │
│ the middleware layer...            │
╰────────────────────────────────────╯

╭────── Sources from Your Codebase ──────╮
│ File                    Relevance      │
│ src/auth/login.py       84.7%          │
│ src/middleware/auth.py  78.2%          │
│ config/security.py      65.3%          │
╰────────────────────────────────────────╯


❯ You › exit

👋 Goodbye! Thanks for using CodeInsight AI
```

---

## 🎨 Question Types You Can Ask

### Language Syntax
```
❯ How do I use list comprehensions in Python?
❯ What's the difference between == and === in JavaScript?
❯ How to destructure objects in TypeScript?
```

### Framework Usage
```
❯ How do I create a custom hook in React?
❯ What's the Vue 3 Composition API?
❯ How to set up routing in Express?
```

### Debugging & Errors
```
❯ Why am I getting "Cannot read property of undefined"?
❯ How to fix CORS errors?
❯ What causes memory leaks in JavaScript?
```

### Best Practices
```
❯ What are SOLID principles?
❯ How to structure a large React application?
❯ When should I use async vs sync code?
```

### Your Codebase
```
❯ How does the payment system work in this project?
❯ Where are environment variables configured?
❯ Show me examples of database queries
❯ How is logging implemented here?
```

---

## 💡 Tips for Best Results

### 1. Be Specific
**Good**: "How do I handle form validation in React using Formik?"
**Better than**: "Form validation?"

### 2. Index Your Project First
```bash
# Index before starting AI mode
codeinsight index .
codeinsight set-project .

# Then start AI mode
codeinsight ai -i
```

### 3. Ask Follow-up Questions
```
❯ How do I use useState?
❯ Show me more complex examples
❯ What are the best practices?
```

### 4. Request Code Examples
```
❯ Give me an example of custom React hooks
❯ Show me how to implement pagination
❯ Provide a complete authentication example
```

---

## 🔧 Requirements

### 1. Ollama Must Be Running
```bash
# Start Ollama service
ollama serve

# Pull a model if needed
ollama pull mistral
```

### 2. Optional: Index a Project
For codebase-specific answers:
```bash
codeinsight index /path/to/your/project
codeinsight set-project /path/to/your/project
```

---

## 🆚 AI Mode vs Regular Commands

### AI Mode (`codeinsight ai -i`)
- ✅ Interactive chat interface
- ✅ Any coding question
- ✅ General programming help
- ✅ Codebase context when available
- ✅ Natural conversation
- ✅ Follow-up questions

### Search Command (`codeinsight search`)
- ✅ Quick code search
- ✅ Non-interactive
- ✅ Best for finding specific code
- ✅ Shows code chunks only
- ❌ No AI explanations

### Chat Command (`codeinsight chat`)
- ✅ Framework-specific questions
- ✅ Uses framework documentation
- ✅ Interactive
- ❌ Limited to indexed frameworks
- ❌ Not for general questions

---

## 🎯 Use Cases

### 1. Learning New Technologies
```bash
$ codeinsight ai -i

❯ You › I'm new to TypeScript. Explain interfaces vs types

❯ You › How do generics work?

❯ You › Give me a practical example of decorators
```

### 2. Debugging Your Code
```bash
$ codeinsight ai -i

❯ You › Why is my React component re-rendering infinitely?

❯ You › How to fix "Maximum call stack exceeded"?

❯ You › Debug this async function that's not working
```

### 3. Understanding Your Codebase
```bash
$ codeinsight ai -i

❯ You › How does user authentication work in this project?

❯ You › Where is the API client configured?

❯ You › Show me all the database models
```

### 4. Code Review Help
```bash
$ codeinsight ai -i

❯ You › What are potential security issues in auth code?

❯ You › How can I optimize this database query?

❯ You › What patterns should I use for error handling?
```

---

## 🚀 Advanced Features

### Combining with Other Commands

```bash
# Index your project
codeinsight index .

# Start AI mode
codeinsight ai -i

# Inside AI mode:
❯ You › How is routing implemented here?

# AI will search your indexed code and explain!
```

### Using Without a Project

```bash
# Works perfectly for general questions
codeinsight ai -i

❯ You › Explain the difference between REST and GraphQL

❯ You › How to implement binary search in Python?

❯ You › What are design patterns?
```

---

## 📊 What You Get

### With Indexed Project
- 🎯 Context-aware answers
- 📂 File references from your code
- 💯 Relevance scores
- 🔍 Specific examples from your project
- ⚡ Fast code search integration

### Without Project
- 💡 General programming knowledge
- 📚 Language/framework explanations
- 🎓 Learning resources
- 💻 Code examples
- 🛠️ Best practices

---

## 🔐 Privacy

✅ **100% Local**: All AI processing via Ollama on your machine
✅ **No Cloud**: Questions never leave your computer
✅ **No Tracking**: Zero telemetry or data collection
✅ **Open Source**: Inspect the code yourself

---

## 🐛 Troubleshooting

### "Ollama server is not running"
```bash
# Start Ollama
ollama serve

# In another terminal
codeinsight ai -i
```

### "No relevant code found"
```bash
# Make sure project is indexed
codeinsight index .
codeinsight set-project .

# Then try again
codeinsight ai -i
```

### Slow Responses
```bash
# Use a smaller/faster model
ollama pull mistral:7b

# Or adjust settings in config
```

---

## 🎉 Summary

**AI Mode** is your personal coding assistant that:
- Answers **ANY** coding question
- Uses your codebase for context
- Works completely offline
- Has a beautiful Gemini UI
- Provides instant, intelligent help

**Get started now:**
```bash
codeinsight ai -i
```

Ask anything - from basic syntax to complex architecture questions!

**Happy coding! 🚀**
