# 🎙️ Voice AI Agent

A conversational AI voice assistant, 100% free and open source.

## 🧠 What does this project do?

This AI agent can:
1. **Listen to you** - Uses Whisper to convert your voice to text
2. **Understand you** - Uses an LLM (Llama 3.1) to comprehend your intent
3. **Take action** - Executes tools (web search, calculator, Wikipedia, etc.)
4. **Respond to you** - Converts the response to speech

## 🏗️ Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ 🎤 Microphone│ ──▶ │   Whisper   │ ──▶ │  LLM Agent  │ ──▶ │  🔊 Speaker  │
│  (Your voice)│     │(Speech→Text)│     │  (Reason)   │     │(Text→Speech)│
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
                                              │
                                              ▼
                                    ┌─────────────────┐
                                    │   🔧 Tools       │
                                    │ • Calculator    │
                                    │ • Web Search    │
                                    │ • Wikipedia     │
                                    └─────────────────┘
```

## 🔄 Program Flow

```
┌──────────────────────────────────────────────────────────────┐
│                                                               │
│  🎤 You record your voice                                    │
│       ↓                                                       │
│  📝 Whisper converts to text                                 │
│       ↓                                                       │
│  🤔 The agent (LLM) processes the text                       │
│       ↓                                                       │
│  🔧 If needed, uses tools (calculator, web, etc.)            │
│       ↓                                                       │
│  💬 Generates a response                                      │
│       ↓                                                       │
│  🔊 Converts to speech and plays it                          │
│       ↓                                                       │
│  🔄 Repeats the cycle                                        │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

## 🤖 How the Agent Works

An **Agent** is an LLM that can:
1. **REASON** about a question
2. **DECIDE** which tools to use
3. **EXECUTE** the tools
4. **OBSERVE** the results
5. **RESPOND** to the user

It's like a loop of "think → act → observe → respond"

### What is LangChain?

LangChain is a framework that makes it easy to create agents. It provides:
- Easy connection with LLMs (OpenAI, Ollama, etc.)
- Tools system
- Memory management (remember conversations)
- Structured prompts

### What is Ollama?

Ollama is a program that allows running LLMs **LOCALLY**:
- You download a model (like Llama 3.1)
- It runs on your computer
- It's 100% FREE and PRIVATE
- No internet needed after downloading

**Recommended models:**
- `llama3.1` - Very good, well-balanced (supports tools)
- `mistral` - Fast and efficient
- `llama3.1:70b` - More powerful (needs lots of RAM)

## 🛠️ Technologies

| Component | Technology | Description |
|-----------|------------|-------------|
| Speech-to-Text | Whisper (OpenAI) | Open source model for voice transcription |
| LLM | Ollama + Llama 3.1 | Language model running locally (with tool support) |
| Agents | LangChain + LangGraph | Framework for creating agents with tools |
| Text-to-Speech | pyttsx3 | Offline voice synthesis |

## 🔧 Tools

In LangChain, **Tools** are functions that the agent can decide to use. The LLM analyzes your question and decides which tool it needs.

**Examples:**
- "What is 25 * 4?" → Uses the calculator
- "What are the latest AI news?" → Uses web search
- "Who was Einstein?" → Uses Wikipedia

### How does Function Calling work?

When the LLM decides to use a tool, it's doing "function calling":
1. You define a normal Python function
2. You "wrap" it with LangChain's `@tool` decorator
3. You give it a clear description (the LLM reads it to decide when to use it)
4. The agent can call it automatically when needed

### Available Tools

| Tool | Description |
|------|-------------|
| 🧮 **Calculator** | Mathematical operations using SymPy (production-ready) |
| 🌐 **Web Search** | Internet search using DuckDuckGo (free, no API key) |
| 📚 **Wikipedia** | Encyclopedia information (free, no API key) |

## 📋 Requirements

- Python 3.10+ (3.12 or 3.13 recommended for best compatibility)
- 8GB RAM minimum (16GB recommended)
- Microphone
- [Ollama](https://ollama.ai/) installed
- [FFmpeg](https://ffmpeg.org/) installed (required for Whisper audio processing)

## 🚀 Installation

### 1. Install FFmpeg
```bash
# Windows (using winget)
winget install Gyan.FFmpeg

# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg
```

### 2. Install Ollama
```bash
# Download from https://ollama.ai/
# Then download the Llama 3.1 model (supports function calling):
ollama pull llama3.1
```

### 3. Create virtual environment and install dependencies
```bash
python -m venv venv

# Windows
.\venv\Scripts\Activate

# macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Run the agent
```bash
python src/main.py
```

## 🧪 Test Individual Components

```bash
# Test voice synthesizer (text-to-speech)
python src/speech/synthesizer.py

# Test voice transcriber (speech-to-text)
python src/speech/transcriber.py

# Test calculator tool
python src/tools/calculator.py

# Test web search tool
python src/tools/web_search.py

# Test Wikipedia tool
python src/tools/wikipedia_search.py

# Test the agent (without voice)
python src/agent/agent.py
```

## 📁 Project Structure

```
voice-ai-agent/
├── src/
│   ├── main.py              # Main entry point
│   ├── speech/
│   │   ├── transcriber.py   # Whisper - converts voice to text
│   │   └── synthesizer.py   # TTS - converts text to voice
│   ├── agent/
│   │   └── agent.py         # Main agent with LangChain
│   └── tools/
│       ├── calculator.py    # Tool: calculator
│       ├── web_search.py    # Tool: web search
│       └── wikipedia_search.py # Tool: Wikipedia
├── requirements.txt
└── README.md
```