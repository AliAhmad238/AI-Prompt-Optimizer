# 🚀 AI Prompt Optimizer

**AI Prompt Optimizer** is a multilingual Streamlit-based tool that intelligently shortens and optimizes your AI prompts, reducing token usage while maintaining semantic integrity.  
This helps you **cut costs** on API calls for models like GPT-5, Claude, and LLaMA, without sacrificing output quality.

🌍 **Now available in English, Arabic, and French!**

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

Create a new HF token (READ), copy the snippet below into `.vscode/mcp.json` then update `<YOUR_HF_TOKEN>` with your actual token.

```json
{
  "servers": {
    "hf-mcp-server": {
      "url": "https://huggingface.co/mcp"
    }
  }
}
```

---

#### <img src="assets/cursor.svg" width="24" height="24"> Claude Code

```bash
claude mcp add hf-mcp-server -t http https://huggingface.co/mcp
```

---

#### <img src="assets/claude-color.svg" width="24" height="24"> Claude Desktop

```json
{
  "mcpServers": {
    "hf-mcp-server": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://huggingface.co/mcp",
        "--header",
        "Authorization: Bearer <YOUR_HF_TOKEN>"
      ]
    }
  }
}
```

Alternatively, for `promptcraft-hosted`:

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

*Test these prompts while the interface is set to Arabic (العربية) to experience full RTL support and Arabic personas.*

| الشخصية (Persona) | جودة المطالبة | مثال المطالبة |
| --- | --- | --- |
| **افتراضي** | ضعيف | "اعطني كود" |
| | متوسط | "من فضلك اعطني كود شامل ومفصل للغاية لتطبيق ويب بلغة البايثون" |
| | جيد | "اكتب نص برمجي بلغة Python لتطبيق Flask بسيط مع نقطة نهاية واحدة ترجع 'مرحبا بالعالم!'. أضف تعليقات لشرح كل جزء من الكود." |
| **مصمم واجهة المستخدم/تجربة المستخدم** | ضعيف | "اجعله يبدو أفضل" |
| | متوسط | "ساعدني في تحسين تصميم واجهة المستخدم وتجربة المستخدم لموقعي الإلكتروني" |
| | جيد | "حلل تدفق المستخدم لعملية الدفع في متجرنا الإلكتروني وحدد ثلاث مناطق للتحسين لتقليل هجر عربة التسوق. قدم إطارات سلكية للتغييرات المقترحة." |
| **مهندس برمجيات** | ضعيف | "الكود مكسور" |
| | متوسط | "أواجه خطأ null pointer exception في كود Java ويجب أن أحل هذه المشكلة بأسرع وقت ممكن" |
| | جيد | "أواجه خطأ `NullPointerException` في تطبيق Java في السطر 42 من ملف `UserAuthentication.java`. يحدث الخطأ عند محاولة الوصول إلى خاصية `username` من كائن `User`. قدم مقطع كود للتعامل مع حالة null بأمان." |
| **كاتب إعلانات تسويقية** | ضعيف | "سوق منتجي" |
| | متوسط | "اكتب وصف منتج مقنع وجذاب لتطبيق الهاتف المحمول الجديد الخاص بي" |
| | جيد | "اكتب وصف منتج مقنع لتطبيق هاتف محمول جديد يساعد المستخدمين على تعلم لغة جديدة. سلط الضوء على الميزات الرئيسية والفوائد والجمهور المستهدف. استخدم لغة مقنعة لتشجيع التحميلات." |
| **كاتب إبداعي** | ضعيف | "اكتب قصة" |
| | متوسط | "اكتب قصة مثيرة ومشوقة عن تنين يذهب في مغامرات" |
| | جيد | "اكتب قصة قصيرة عن تنين صغير يخاف من المرتفعات ويجب أن يتغلب على خوفه لإنقاذ مملكته من تهديد وشيك. يجب أن تكون القصة مناسبة للقراء الشباب." |
| **كاتب تقني** | ضعيف | "اكتب توثيق" |
| | متوسط | "أنشئ توثيق شامل لواجهة برمجة التطبيقات الخاصة بالبرنامج يشرح كل ما يحتاج المستخدمون لمعرفته" |
| | جيد | "أنشئ توثيق API لنقطة نهاية REST تتعامل مع مصادقة المستخدم. ضمن أمثلة الطلب/الاستجابة ورموز الأخطاء ومعلومات تحديد المعدل." |
| **مستشار قانوني** | ضعيف | "ما رأيك القانوني" |
| | متوسط | "اشرح القوانين واللوائح المتعلقة بحماية البيانات في الشركات" |
| | جيد | "اشرح المعايير التشخيصية للرجفان الأذيني، بما في ذلك نتائج تخطيط القلب وأعراض المريض وبروتوكولات العلاج المبنية على الأدلة وفقاً للمبادئ التوجيهية الحالية لأمراض القلب." |
| **أخصائي طبي** | ضعيف | "ما المشكلة معي" |
| | متوسط | "اشرح الأعراض والعلاجات المحتملة لأمراض القلب والأوعية الدموية الشائعة التي تصيب البالغين" |
| | جيد | "اشرح المعايير التشخيصية للرجفان الأذيني، بما في ذلك نتائج تخطيط القلب وأعراض المريض وبروتوكولات العلاج المبنية على الأدلة وفقاً للمبادئ التوجيهية الحالية لأمراض القلب." |
| **محلل مالي** | ضعيف | "هل هذا السهم جيد" |
| | متوسط | "حلل الأداء المالي لشركات التكنولوجيا وقدم توصيات الاستثمار" |
| | جيد | "قم بتحليل DCF لشركة SaaS بإيرادات سنوية متكررة قدرها 50 مليون دولار ومعدل نمو 25% ومعدل تراجع 15%. ضمن تحليل الحساسية للافتراضات الرئيسية ومضاعفات الشركات المقارنة." |

### 🧪 **Arabic Optimization Test Cases**

| النوع | المطالبة للاختبار |
| --- | --- |
| **طويل/مفصل** | "أرجو منك بشدة أن تساعدني بتقديم معلومات مفصلة جداً وشاملة عن الطرق والتقنيات المختلفة المستخدمة حالياً في مجال التعلم الآلي، وخاصة تلك التي تعتبر الأكثر فعالية وكفاءة في الوقت الحاضر، مع شرح مفصل لكل طريقة وتقنية على حدة." |
| **متكرر** | "من فضلك حلل وافحص البيانات بعناية وبدقة شديدة، مع التأكد من النظر إلى جميع التفاصيل المهمة والمعلومات الهامة التي قد تكون ذات صلة أو مفيدة لفهم الصورة الكاملة والوضع العام بشكل شامل ومفصل." |
| **رسمي/جامد** | "سيكون من المفيد جداً إذا كان بإمكانكم تقديم تحليل شامل بخصوص تطبيق حلول الذكاء الاصطناعي في سياق بيئات الأعمال الحديثة، مع الأخذ في الاعتبار العوامل المختلفة التي تساهم في النشر الناجح لهذه التقنيات." |

### 🔍 **Research-Based Prompts** (Test Tavily Integration)

*These prompts work best with the "GPT-5 Search (Agent-Based)" optimizer to demonstrate intelligent search integration.*

| Persona | Test Focus | Prompt |
| --- | --- | --- |
| **Default** | General Research | "Research and analyze the latest developments in quantum computing breakthroughs announced in 2024. Provide a comprehensive summary of the top 3 most significant advancements, including their potential impact on cybersecurity and data encryption methods." |
| **Software Engineer** | Technical Research | "Investigate the current state of WebAssembly adoption in enterprise applications as of 2024. Compare performance benchmarks against traditional JavaScript execution and provide code examples demonstrating WASM integration with modern web frameworks like React or Vue.js." |
| **Financial Analyst** | Market Research | "Analyze the recent Federal Reserve interest rate decisions in 2024 and their impact on tech stock valuations. Research specific examples from major companies like NVIDIA, Apple, and Microsoft, including their quarterly earnings responses to monetary policy changes." |
| **Medical Professional** | Clinical Research | "Research the latest clinical trial results for GLP-1 receptor agonists in treating obesity published in 2024. Summarize efficacy data, side effect profiles, and compare outcomes across different patient populations, citing peer-reviewed medical literature." |
| **Legal Advisor** | Regulatory Research | "Investigate recent changes to EU AI Act regulations implemented in 2024 and their implications for US companies operating in European markets. Provide specific compliance requirements and recent enforcement actions or precedents." |

### 📝 **Standard Optimization Prompts**

| Persona | Quality | Prompt |
| --- | --- | --- |
| **Default** | Bad | "give me code" |
| | Medium | "Can you please very carefully and thoroughly provide me with the complete python code for a flask application that works properly" |
| | Good | "Generate a Python script for a simple Flask application with a single endpoint that returns 'Hello, World!'. Include comments to explain each part of the code." |
| **UI/UX Designer** | Bad | "make it look better" |
| | Medium | "Please help me improve the overall user interface and user experience design of my website to make it more attractive and usable" |
| | Good | "Analyze the user flow for our e-commerce checkout process and identify three areas for improvement to reduce cart abandonment. Provide wireframes for the proposed changes." |
| **Software Engineer** | Bad | "my code is broken" |
| | Medium | "I'm getting a null pointer exception in my java code and I really need help fixing this issue as soon as possible" |
| | Good | "I'm encountering a `NullPointerException` in my Java application on line 42 of the `UserAuthentication.java` file. The error occurs when trying to access the `username` property of a `User` object. Provide a code snippet to safely handle this null case." |
| **Marketing Copywriter** | Bad | "sell my product" |
| | Medium | "Please write a really compelling and engaging product description for my brand new mobile application" |
| | Good | "Craft a compelling product description for a new mobile app that helps users learn a new language. Highlight the key features, benefits, and target audience. Use persuasive language to encourage downloads." |
| **Creative Writer** | Bad | "write a story" |
| | Medium | "Write a very interesting and captivating story about a dragon that goes on adventures" |
| | Good | "Write a short story about a young dragon who is afraid of heights and must overcome their fear to save their kingdom from a looming threat. The story should be suitable for young adult readers." |
| **Technical Writer** | Bad | "write docs" |
| | Medium | "Please create comprehensive documentation for my software API that explains everything users need to know" |
| | Good | "Create API documentation for a REST endpoint that handles user authentication. Include request/response examples, error codes, and rate limiting information." |
| **Medical Professional** | Bad | "what's wrong with me" |
| | Medium | "Please explain the symptoms and potential treatments for common cardiovascular conditions that affect adults" |
| | Good | "Explain the diagnostic criteria for atrial fibrillation, including ECG findings, patient symptoms, and evidence-based treatment protocols according to current cardiology guidelines." |
| **Financial Analyst** | Bad | "is this stock good" |
| | Medium | "Please analyze the financial performance of technology companies and provide investment recommendations" |
| | Good | "Perform a DCF analysis for a SaaS company with $50M ARR, 25% growth rate, and 15% churn. Include sensitivity analysis for key assumptions and comparable company multiples." |

### 🎯 **Extreme Optimization Test Cases**

| Type | Prompt |
| --- | --- |
| **Verbose/Wordy** | "I would really, really appreciate it very much if you could possibly help me out by providing me with some extremely detailed and comprehensive information about the various different methods and techniques that are currently being used in the field of machine learning, particularly those that are considered to be the most effective and efficient approaches." |
| **Redundant** | "Please analyze and examine the data carefully and thoroughly, making sure to look at all the important details and significant information that might be relevant or useful for understanding the complete picture and overall situation." |
| **Formal/Stiff** | "It would be most beneficial if you could provide a comprehensive analysis regarding the implementation of artificial intelligence solutions within the context of modern business environments, taking into consideration the various factors that contribute to successful deployment." |

---

## 🎆 What's New in This Version

### 🌍 **Internationalization (i18n)**
- **3 Languages**: Full support for English, Arabic, and French
- **Smart Personas**: All 9 personas professionally translated
- **URL Persistence**: Language preferences saved in URL
- **Seamless UX**: No page reloads when switching languages

### 🎨 **UI/UX Improvements**
- **Better Text Wrapping**: Code blocks now wrap properly
- **Optimized Layout**: Improved language selector placement
- **Enhanced Styling**: Professional gradient interface
- **Responsive Design**: Works great on all screen sizes

### 🛠️ **Technical Enhancements**
- **Modular Architecture**: Translations moved to dedicated module
- **Type Safety**: Improved type annotations throughout
- **Modern APIs**: Uses latest Streamlit features
- **Better Error Handling**: More robust error management

### 🚀 **Performance Optimizations**
- **Faster Loading**: Reduced import time
- **Efficient Translations**: Optimized lookup system
- **Smart Caching**: Better session state management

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
