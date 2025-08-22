# 🚀 AI Prompt Optimizer

**AI Prompt Optimizer** is a Streamlit based tool that intelligently shortens and optimizes your AI prompts reducing token usage while maintaining meaning.  
This helps you **cut costs** on API calls for models like GPT-5, Claude, and LLaMA, without sacrificing output quality.

---

## 📸 Screenshots

### Main Interface

![Main UI](assets/01.png)

### Main Interface

![Detailed Results](assets/main_ui.png)

### Detailed Results

![Detailed Results](assets/detailed_results.png)

---

## ✨ Features

- **Dual Optimization Modes**
  - **Local Optimizer:** Uses spaCy and Lemminflect for fast, rule-based optimization.
  - **LLM-based Optimizer:** Uses GPT-5 for more advanced, context-aware optimization.
- **Cost Savings Calculation**
  - Model-specific cost rates for GPT-4, Claude Opus, Claude Sonnet, and LLaMA 2.
  - Custom cost inputs for other models.
  - Percentage and dollar savings displayed instantly.
- **Download & Share**
  - Export optimized prompts.
  - Share savings stats.
- **Interactive Control**
  - Adjustable optimization aggressiveness for the local optimizer.
  - Live token and cost reduction stats.

---

## 🛠 Tech Stack

- [Streamlit](https://streamlit.io/) — UI framework
- [spaCy](https://spacy.io/) — Linguistic processing
- [tiktoken](https://github.com/openai/tiktoken) — Token counting
- [Lemminflect](https://github.com/bjascob/LemmInflect) — Lemmatization
- [OpenAI](https://github.com/openai/openai-python) — LLM integration
- Python 3.9+

---

## 📦 Installation

### (Recommended) Installation with uv

`uv` is a fast Python package installer and resolver, written in Rust. It can be used as a drop-in replacement for `pip` and `pip-tools`.

```bash
# Install uv
pip install uv

# Create a virtual environment
uv venv

# Activate the virtual environment
source .venv/bin/activate

# Install dependencies from pyproject.toml
uv pip install -e .
```

### Installation with pip

```bash
git clone https://github.com/yourusername/ai-prompt-optimizer.git
cd ai-prompt-optimizer
pip install -r requirements.txt
```

Create a `.env` file in the root of the project and add your API key:
```
AIMLAPI_API_KEY=<YOUR_API_KEY>
```

---

## ▶️ Usage

```bash
streamlit run app.py
```

1.  Select the **LLM Model** you want to calculate the cost for.
2.  Choose your **Optimization Model**:
    *   **spaCy + Lemminflect:** For local, rule-based optimization.
    *   **GPT-5:** For LLM-based optimization.
3.  Paste your prompt into the **Original Prompt** box.
4.  If using the local optimizer, adjust the **Optimization Level** slider.
5.  Click **Optimize**.
6.  View token & cost savings instantly.

---

## 📊 Optimization Logic

The optimizer applies one of two methods:

1.  **Local Optimizer (spaCy + Lemminflect):**
    *   **Regex-based text rules** (filler removal, phrase shortening, structure simplification)
    *   **Linguistic lemmatization** (optional aggressive optimization)
2.  **LLM-based Optimizer (GPT-5):**
    *   Sends the prompt to the `openai/gpt-5-chat-latest` model via the `aimlapi.com` endpoint for optimization.

Token counting is done with `tiktoken` for accurate savings estimation.

---

## 📂 Project Structure

```
.
├── app.py                # Streamlit UI
├── engine.py             # Local optimization logic
├── llm_optimizer.py      # LLM-based optimization logic
├── requirements.txt      # Python dependencies
├── pyproject.toml        # Project configuration
├── .env                  # API key storage
├── assets/
│   ├── main_ui.png
│   └── detailed_results.png
└── README.md
```

---

## 💡 Example

**Original Prompt:**

```
Could you please carefully write a very detailed explanation of the process
that happens when water turns into ice? I need this in JSON format with keys:
'process_name', 'temperature'. Also, include both advantages and disadvantages of this transition.
```

**Optimized Prompt (spaCy + Lemminflect, 70% Aggressive):**

```
explanation process water ice format keys temperature advantages disadvantages transition
```

**Savings:**

- **Tokens:** ↓ 78.8% (41 tokens saved)
- **Cost:** ↓ 78.8% per API call

---

## 📜 License

MIT License — feel free to use and modify.

---

## 🤝 Contributing to Team Promptcraft

![Main UI](assets/02.png)

---

## ⭐ Show Your Support

If you find this useful, **star this repo** on GitHub and share it with your network!