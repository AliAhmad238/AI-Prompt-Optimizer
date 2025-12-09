# 🚀 AI Prompt Optimizer

**AI Prompt Optimizer** is a multilingual Streamlit-based tool that intelligently shortens and optimizes your AI prompts, reducing token usage while maintaining semantic integrity.
This helps you **cut costs** on API calls for models like GPT-5, Claude, and LLaMA, without sacrificing output quality.

🌍 **Now available in English, Arabic, and French!**

### 🏆 Hackathon Project

This project was created as part of the [Co-Creating with GPT-5 Hackathon](https://lablab.ai/event/co-creating-with-gpt-5/promptcraft/ai-prompt-optimizer) hosted by Lablab AI.

---

## ✨ Key Features

### 🌐 **Multilingual Support**
- **Three Languages:** Full interface localization in English, Arabic, and French
- **URL Persistence:** Language preference saved in URL for easy sharing
- **Persona Localization:** All optimization personas translated to selected language
- **Seamless Switching:** Instant language changes without page reload

### 🚀 **Triple Optimization Modes**
- **Local Optimizer:** Uses spaCy and Lemminflect for fast, rule-based optimization
- **LLM-based Optimizer (LangChain):** Uses GPT-5 for advanced, context-aware optimization with **9 specialized personas**
- **Agent-based Optimizer (LangGraph):** Uses a GPT-5 powered ReAct agent for intelligent, autonomous optimization with search capabilities

### 🎨 **Enhanced UI/UX Design**
- Modern gradient-based interface with professional styling
- Responsive design with clean visual hierarchy
- Improved text wrapping for better code readability
- Optimized language selector placement

### 📊 **Advanced Analysis & Cost Calculation**
- **Accurate Token Counting:** Uses `o200k_base` encoding for GPT-5 compatibility
- **Real-time Savings:** Instant cost and percentage reduction calculations
- **Multiple LLM Support:** Cost rates for GPT-4, GPT-5, Claude Opus, Claude Sonnet, and LLaMA 2
- **Custom Pricing:** Support for custom model cost inputs

### 🔍 **Tavily Search Integration**
- Web search capabilities for the LangGraph agent
- Real-time information enhancement for prompts
- Research-enhanced optimization results

### 💾 **Export & Share**
- Download optimized prompts as text files
- Share savings statistics and optimization methods
- URL-based language sharing

---

## 📸 Screenshots

### Main Application Interface
![Main UI](assets/01.png)

### Optimization Options
![Optimization Options](assets/optimization-options.png)

### spaCy Optimization Results
![spaCy Optimization Results](assets/details-result-of-spacy.png)

### GPT-5 Simple LLM Optimization Results
![GPT-5 Simple LLM Optimization Results](assets/details-result-of-simple-llm.png)

### GPT-5 Agent-Based Search Optimization Results
![GPT-5 Agent-Based Search Optimization Results](assets/result-gpt-search.png)

### Arabic Interface - GPT-5 Medical Persona Optimization
![Arabic Interface - GPT-5 Medical Persona Optimization](assets/detail-result-arabic-gpt5-personna-medical.png)

### MCP Server Connection
![MCP Server Connection](assets/connecting-mcp.png)

---

## 🛠 Tech Stack

- **[Streamlit](https://streamlit.io/)** — Modern UI framework with internationalization support
- **[spaCy](https://spacy.io/)** — Advanced linguistic processing and NLP
- **[tiktoken](https://github.com/openai/tiktoken)** — Accurate token counting for cost estimation
- **[Lemminflect](https://github.com/bjascob/LemmInflect)** — Advanced lemmatization and linguistic optimization
- **[OpenAI](https://github.com/openai/openai-python)** — GPT-5 integration via AIMLAPI
- **[LangChain](https://python.langchain.com/docs/get_started/introduction)** — LLM framework for simple optimization
- **[LangGraph](https://langchain-ai.github.io/langgraph/)** — Building stateful, multi-actor applications with LLMs
- **[Tavily](https://tavily.com/)** — Search API for research-enhanced optimization
- **Custom Translations Module** — Modular internationalization system
- **Python 3.12+** — Modern Python with advanced type support

---

## 📦 Installation

### 🎆 Quick Start (Recommended)

**Using uv (Fast Rust-based installer):**

```bash
# Install uv
pip install uv

# Clone the repository
git clone https://github.com/yourusername/ai-prompt-optimizer.git
cd ai-prompt-optimizer

# Create and activate virtual environment
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv pip install -e .
```

### 🐍 Traditional pip Installation

```bash
git clone https://github.com/yourusername/ai-prompt-optimizer.git
cd ai-prompt-optimizer
pip install -r requirements.txt
```

### 🔑 Environment Configuration

Create a `.env` file in the root directory:

```env
# Required for LLM-based optimization
AIMLAPI_API_KEY=your_aimlapi_key_here

# Required for agent-based search optimization
TAVILY_API_KEY=your_tavily_key_here
```

**API Key Sources:**
- **AIMLAPI**: Get your key from [aimlapi.com](https://aimlapi.com)
- **Tavily**: Get your key from [tavily.com](https://tavily.com)

---

## ▶️ Usage

### 🚀 Starting the Application

```bash
streamlit run app.py
```

### 🌍 Language Selection

1. **Choose Your Language**: Select from English, Arabic, or French in the top-right corner
2. **URL Persistence**: Your language preference is saved in the URL for easy sharing
3. **Instant Switching**: Language changes apply immediately without page reload

### 🛠️ Optimization Workflow

1. **Select LLM Model**: Choose your target model for cost calculation (GPT-4, GPT-5, Claude, etc.)
2. **Choose Optimization Method**:
   - **spaCy + Lemminflect**: Fast, local, rule-based optimization
   - **GPT-5 (Simple LLM)**: Context-aware optimization with persona selection
   - **GPT-5 Search (Agent-Based)**: Intelligent optimization with web search capabilities
   - **Agent (Chat Interface)**: Interactive chat-based optimization
3. **Configure Settings**:
   - **For Local Optimizer**: Adjust the optimization level slider (higher = more aggressive)
   - **For LLM Optimizers**: Select from 9 specialized personas:
     - Default, UI/UX Designer, Software Engineer, Marketing Copywriter
     - Creative Writer, Technical Writer, Legal Advisor, Medical Professional, Financial Analyst
   - **API Keys**: Optionally provide AIMLAPI and Tavily keys (or use .env file)
4. **Enter Your Prompt**: Paste your original prompt in the text area
5. **Optimize**: Click the "Optimize" button to process your prompt
6. **Review Results**: View token savings, cost reduction, and download optimized prompts

### 📊 Understanding Results

- **Token Reduction**: Percentage and absolute token savings
- **Cost Savings**: Dollar amount saved per API call
- **Optimization Details**: View applied optimizations and share results
- **Download**: Export your optimized prompt as a text file

---

## 🔌 Connect to MCP Server

### Setup with your AI assistant

[Share feedback](#)

---

#### <img src="assets/vscode.svg" width="24" height="24"> VSCode MCP

Add the snippet below to your `.vscode/mcp.json` file:

```json
{
  "servers": {
    "promptcraft-hosted": {
      "url": "https://bm-prompt-enhancer.fastmcp.app/mcp"
    }
  }
}
```

---

#### <img src="assets/cursor.svg" width="24" height="24"> Claude Code

```bash
claude mcp add promptcraft-hosted -t http https://bm-prompt-enhancer.fastmcp.app/mcp
```

---

#### <img src="assets/claude-color.svg" width="24" height="24"> Claude Desktop

Add to your Claude Desktop configuration file:

```json
{
  "mcpServers": {
    "promptcraft-hosted": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://bm-prompt-enhancer.fastmcp.app/mcp"]
    }
  }
}
```

---

## 📊 Optimization Logic

The optimizer applies one of four sophisticated methods:

### 1. 🚀 **Local Optimizer (spaCy + Lemminflect)**
- **Regex-based text rules**: Filler removal, phrase shortening, structure simplification
- **Linguistic lemmatization**: Advanced grammatical optimization
- **Adjustable aggressiveness**: Control optimization intensity with slider
- **Speed**: Fastest option, runs entirely offline

### 2. 🤖 **LLM-based Optimizer (GPT-5, LangChain)**
- **Model**: Uses `openai/gpt-5-chat-latest` via `aimlapi.com` endpoint
- **Persona-Guided**: Choose from 9 specialized personas for context-aware optimization
- **Quality**: High-quality semantic preservation
- **Speed**: Medium, depends on API latency

### 3. 🔍 **Agent-based Optimizer (GPT-5, LangGraph)**
- **ReAct Agent**: Uses LangGraph for autonomous decision-making
- **Search Integration**: Automatically uses Tavily Search API when beneficial
- **Intelligence**: Most sophisticated optimization with real-time information
- **Context-Aware**: Understands when to research additional information

### 4. 💬 **Interactive Chat Interface**
- **Conversational**: Chat-based optimization with memory
- **Iterative**: Refine prompts through multiple interactions
- **Personalized**: Learns from conversation context

### 📝 **Specialized Personas** (Available in all languages)

| Persona | Optimization Focus | Best For |
|---------|-------------------|----------|
| **Default** | General optimization | Most prompts |
| **UI/UX Designer** | User experience clarity | Design-related prompts |
| **Software Engineer** | Technical precision | Code and development |
| **Marketing Copywriter** | Persuasive language | Marketing content |
| **Creative Writer** | Artistic expression | Creative writing |
| **Technical Writer** | Documentation clarity | Technical documentation |
| **Legal Advisor** | Precise legal language | Legal documents |
| **Medical Professional** | Medical accuracy | Healthcare content |
| **Financial Analyst** | Financial terminology | Financial analysis |

### 📎 **Advanced Tokenization**
- **Model-Specific Encoding**: Uses `o200k_base` for GPT-5 and latest models
- **Fallback Support**: Automatically falls back to `cl100k_base` for compatibility
- **Accurate Counting**: Provides precise token estimates for cost calculations
- **Real-time Updates**: Token counts update instantly as you type

---

## 📂 Project Structure

```
.
├── .github/              # GitHub Actions workflows
├── assets/               # Images and UI assets
├── mcp/                  # MCP server implementation
├── .env                  # Environment variables (not in repo)
├── .gitignore            # Git ignore rules
├── .python-version       # Python version specification
├── app.py                # 🏠 Main Streamlit application
├── translations.py       # 🌍 Internationalization module
├── app_enhanced.py       # Enhanced UI version (experimental)
├── engine.py             # ⚙️ Local optimization engine
├── llm_optimizer.py      # 🤖 LLM and agent optimization
├── main.py               # Alternative entry point
├── Dockerfile            # 🐳 Container configuration
├── install.sh            # Installation script
├── start.sh              # Startup script
├── setup.sh              # Setup script
├── nixpacks.toml         # Nixpacks deployment config
├── railway.toml          # Railway deployment config
├── pyproject.toml        # 📦 Project configuration (uv)
├── requirements.txt      # 📦 Dependencies (pip)
├── uv.lock               # uv lock file
└── README.md             # This documentation
```

### 📚 **Core Modules**

| File | Purpose | Key Features |
|------|---------|-------------|
| **app.py** | Main UI application | Streamlit interface, language switching, cost calculation |
| **translations.py** | Internationalization | 3-language support, persona translations, helper functions |
| **engine.py** | Local optimization | spaCy + Lemminflect processing, rule-based optimization |
| **llm_optimizer.py** | AI optimization | LangChain/LangGraph integration, persona system, search |
| **mcp/** | MCP server | Model Control Protocol implementation, FastMCP server |

---

## 💡 Example Prompts for Testing

### 🌍 **Multilingual Testing**

Test the internationalization features by switching between languages and observing how personas and UI elements change.

**Quick Test**: Switch to French, select "Rédacteur marketing" persona, then switch to Arabic and select "كاتب إعلانات تسويقية" — notice they're the same persona in different languages!

### 🇲🇦 **Arabic Testing Examples**

*Test these prompts in Arabic (العربية) to experience full RTL support.*

| الشخصية (Persona) | مثال المطالبة |
| --- | --- |
| **افتراضي** | "اكتب نص برمجي بلغة Python لتطبيق Flask بسيط مع نقطة نهاية واحدة ترجع 'مرحبا بالعالم!'" |
| **مهندس برمجيات** | "أواجه خطأ `NullPointerException` في تطبيق Java في السطر 42 من ملف `UserAuthentication.java`" |
| **كاتب إعلانات تسويقية** | "اكتب وصف منتج مقنع لتطبيق هاتف محمول جديد يساعد المستخدمين على تعلم لغة جديدة" |

### 🔍 **Research-Based Prompts** (Test Tavily Integration)

*Test with "GPT-5 Search (Agent-Based)" optimizer for intelligent search integration.*

**Example**: "Research quantum computing breakthroughs in 2024 and analyze their impact on cybersecurity and encryption methods."

### 📝 **Optimization Quality Examples**

| Quality | Example Prompt |
| --- | --- |
| **Bad** | "give me code" or "make it look better" |
| **Medium** | "Please help improve the UI/UX design of my website to make it more attractive" |
| **Good** | "Generate a Python Flask app with a /hello endpoint returning 'Hello, World!' with inline comments" |
| **Verbose** | "I would really, really appreciate it very much if you could possibly help me out by providing me with some extremely detailed and comprehensive information..." |

---

## 📜 License

MIT License — feel free to use, modify, and distribute.

---

## 🤝 Contributing to Team Promptcraft

![Team Promptcraft](assets/02.png)

We welcome contributions! Here's how you can help:

1. **🌍 Add More Languages**: Help us support more languages
2. **🤖 Improve Personas**: Enhance optimization personas
3. **📊 Add Features**: Contribute new optimization methods
4. **🐛 Report Issues**: Help us fix bugs and improve UX
5. **📝 Documentation**: Improve our docs and examples

---

## ⭐ Show Your Support

If you find AI Prompt Optimizer useful:

- ⭐ **Star this repo** on GitHub
- 👤 **Share** it with your network
- 💬 **Join our community** discussions
- 📝 **Write** about your optimization results

**Happy Optimizing!** 🚀
