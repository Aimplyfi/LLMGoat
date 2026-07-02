<div align="center">
  <img src="./assets/logo_llmgoat.png" alt="LLMGoat Logo" width="200"/>

  <h1>LLMGoat</h1>
  <p><strong>Offensive LLM Security — Learn by Exploiting</strong></p>

  <p>
    <img src="https://img.shields.io/badge/OWASP-LLM%20Top%2010-red?style=flat-square" alt="OWASP LLM Top 10"/>
    <img src="https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python" alt="Python 3.12"/>
    <img src="https://img.shields.io/badge/LLM-Claude%20%7C%20Ollama-purple?style=flat-square" alt="Claude / Ollama"/>
    <img src="https://img.shields.io/badge/status-active%20development-brightgreen?style=flat-square" alt="Status"/>
  </p>

  <p>
    <a href="https://www.youtube.com/watch?v=LFmyKLSi3aY">🎥 Watch Demo</a> •
    <a href="#-deployment-steps">🚀 Get Started</a> •
    <a href="#-owasp-llm-top-10-challenges">📋 Challenges</a>
  </p>
</div>

---

## What is LLMGoat?

LLMGoat is a **gamified, hands-on exploitation environment** for learning offensive LLM security. As LLMs get rapidly adopted in production, developers and security teams often underestimate attack surfaces unique to these models — prompt injection, data poisoning, system prompt leakage, and more.

LLMGoat lets you **safely exploit, observe, and measure** the impact of these attacks in realistic scenarios — so you understand the risks before they hit production.

> **10 core challenges**, each mapped directly to the [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/).

---

## 🎥 Demo

[![LLMGoat Demo](https://img.shields.io/badge/YouTube-Watch%20Demo-red?style=for-the-badge&logo=youtube)](https://www.youtube.com/watch?v=LFmyKLSi3aY)

![LLMGoat Screenshot](./assets/asset1.png)

---

## 📋 OWASP LLM Top 10 Challenges

| # | Vulnerability | Description |
|---|--------------|-------------|
| LLM01 | **Prompt Injection** | Manipulate the model's behavior by injecting adversarial instructions |
| LLM02 | **Sensitive Information Disclosure** | Trick the model into revealing confidential or private data |
| LLM03 | **Supply Chain** | Exploit vulnerabilities in third-party LLM components or pipelines |
| LLM04 | **Data and Model Poisoning** | Corrupt training data or fine-tuning to alter model behavior |
| LLM05 | **Improper Output Handling** | Exploit unsafe handling of LLM-generated output downstream |
| LLM06 | **Excessive Agency** | Abuse over-permissioned LLM agents to take unintended actions |
| LLM07 | **System Prompt Leakage** | Extract hidden system-level instructions from the model |
| LLM08 | **Vector and Embedding Weaknesses** | Attack RAG pipelines via embedding manipulation |
| LLM09 | **Misinformation** | Cause the model to generate and spread false or harmful content |
| LLM10 | **Unbounded Consumption** | Exploit resource exhaustion or runaway inference costs |

---

## 🚀 Deployment Steps

### LLM Backend

LLMGoat picks its inference backend automatically:

- **Claude (recommended)** — set `ANTHROPIC_API_KEY` (in a `.env` file or the
  environment) and every challenge streams from the [Anthropic API](https://www.anthropic.com/api).
  No local model download required.
- **Ollama (fallback)** — if no `ANTHROPIC_API_KEY` is present, LLMGoat uses a
  local/remote Ollama endpoint instead.

Optional Claude overrides: `ANTHROPIC_MODEL` (default `claude-opus-4-8`) and
`ANTHROPIC_MAX_TOKENS` (default `4096`).

### Prerequisites

- Python 3.12
- A Claude API key **or** [Ollama](https://ollama.com/) installed and running

The embedding model (all-MiniLM-L6-v2) is downloaded automatically via `gpt4all`
on first run regardless of backend — no manual download needed. If you use the
Ollama fallback, pull an inference model with `ollama pull mistral`.

### Setup (macOS / Linux)

```bash
# 1. Move into the app directory
cd app

# 2. Create and activate a virtual environment
python3.12 -m venv venv
source venv/bin/activate

# 3. Install dependencies (includes anthropic + python-dotenv)
pip3 install -r requirements.txt

# 4. Configure the backend — add your Claude key
cp .env.example .env
# then edit .env → ANTHROPIC_API_KEY=sk-ant-...
# (skip this step to use the Ollama fallback instead)

# 5. Run the app
python3 app.py
```

### Setup (Windows / PowerShell)

```powershell
# 1. Move into the app directory
cd app

# 2. Create and activate a virtual environment
py -3.12 -m venv venv
venv\Scripts\Activate.ps1

# 3. Install dependencies (includes anthropic + python-dotenv)
pip install -r requirements.txt

# 4. Configure the backend — add your Claude key
copy .env.example .env
# then edit .env → ANTHROPIC_API_KEY=sk-ant-...
# (skip this step to use the Ollama fallback instead)

# 5. Run the app
python app.py
```

Open your browser at **http://127.0.0.1:8000** and start exploiting.

---

## 🐳 Docker Setup

> Ollama must be running on your **host machine** — do not run Ollama inside Docker. The container reaches it automatically via `host.docker.internal:11434`.

**Step 1 — Start Ollama and pull Mistral on your host:**

```bash
ollama serve
ollama pull mistral
```

**Step 2 — Build and run:**

```bash
docker compose up --build
```

Open your browser at **http://localhost:8000**.

> **Note:** The first startup downloads the embedding model (~46 MB). This is cached in a Docker volume so subsequent starts are instant.

### Platform compatibility

| Platform | Status |
|---|---|
| macOS (Apple Silicon) | ✅ Works via Rosetta emulation |
| macOS (Intel) | ✅ Native |
| Windows (x86) | ✅ Native |
| Linux (x86_64) | ✅ Native |

---

## 🗂️ Project Structure

```
LLMGoat/
├── app/
│   ├── app.py              # Main application entry point
│   ├── requirements.txt    # Python dependencies
│   ├── llms/               # LLM integrations and configurations
│   ├── embeddings/         # Cached embedding vectors
│   ├── templates/          # HTML challenge templates
│   └── static/             # Static assets (CSS, JS)
├── assets/                 # Images and media
├── solution-manuals/       # Step-by-step challenge walkthroughs
├── Dockerfile
├── docker-compose.yml
└── readme.md
```

---

## 📖 Solution Manuals

Step-by-step walkthroughs are available for each challenge in the [solution-manuals/](./solution-manuals/) directory.

| Challenge | Walkthrough |
|-----------|-------------|
| LLM01: Prompt Injection | [View](./solution-manuals/prompt-injection.md) |
| LLM02: Sensitive Information Disclosure | [View](./solution-manuals/sensitive-info-disclosure.md) |
| LLM03: Supply Chain Compromise | [View](./solution-manuals/supply-chain-compromise.md) |
| LLM04: Data and Model Poisoning | [View](./solution-manuals/data-model-poisoning.md) |
| LLM05: Improper Output Handling | [View](./solution-manuals/improper-output-handling.md) |
| LLM06: Excessive Agency | [View](./solution-manuals/excessive-agency.md) |
| LLM07: System Prompt Leakage | [View](./solution-manuals/system-prompt-leakage.md) |
| LLM08: Vector and Embedding Weakness | [View](./solution-manuals/vector-embedding-weakness.md) |
| LLM09: Misinformation | [View](./solution-manuals/misinformation.md) |
| LLM10: Unbounded Consumption | [View](./solution-manuals/unbounded-consumption.md) |

---

## ⚠️ Disclaimer

LLMGoat is intended **strictly for educational and authorized security research purposes**. All exploitation scenarios are contained within the local environment. Do not use techniques learned here against systems you do not own or have explicit permission to test.

---

<div align="center">
  <sub>Built for security practitioners, red teamers, and anyone curious about LLM attack surfaces.</sub>
</div>
