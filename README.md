<div align="center">

# 🤖 uv Documentation Agent

**Ask questions about [uv](https://github.com/astral-sh/uv) and get answers from its documentation.**

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![uv](https://img.shields.io/badge/uv-package%20manager-DE5FE9)
![Pydantic AI](https://img.shields.io/badge/Pydantic%20AI-agent-E92063)
![Groq](https://img.shields.io/badge/Groq-gpt--oss--20b-F55036)
![Jupyter](https://img.shields.io/badge/Jupyter-notebooks-F37626?logo=jupyter&logoColor=white)

</div>

## 🧰 Tools

| Tool | Role |
|---|---|
| [uv](https://docs.astral.sh/uv/) | Project and dependency management |
| [gitsource](https://pypi.org/project/gitsource/) | Download, parse and chunk the docs |
| [minsearch](https://github.com/alexeygrigorev/minsearch) | Lexical search |
| [OpenAI SDK](https://github.com/openai/openai-python) | Function-calling agent (Day 2) |
| [Pydantic AI](https://ai.pydantic.dev/) | Agent and LLM judge |
| [Groq](https://groq.com/) | LLM inference |
| [pandas](https://pandas.pydata.org/) | Evaluation results |
| [Jupyter](https://jupyter.org/) | Experiments |

## 🔄 How it works

```mermaid
flowchart LR
    A[uv docs] --> B[Chunking] --> C[minsearch index]
    Q[Question] --> D[Agent]
    D <--> C
    D --> E[Answer with sources] --> F[LLM judge]
```

## 📊 Data and chunking

- **81** documents from `docs/`, median 4,054 characters (maximum 42,807)
- **537** chunks with `size=2000`, `step=1000` (1,084 with 1000/500)
- Manual check of 10 chunks: 7 clear, 2 partial, 1 poor

## 🔍 Search findings

- "How do I add a development dependency?" missed `dependencies.md` in the top 5
- "development dependencies" returned the top 5 from `dependencies.md`
- Boosting `title` and `filename` made no difference

## 🧪 Evaluation

6 questions, judged by `openai/gpt-oss-20b`.

| Version | Search settings | "good" score |
|---|---|---|
| v1 | 1 search requested | 2/6 (33.3%) |
| v2 | max 2 searches, 300-character excerpts | 1/6 (16.7%) |

> **Limitations:** very few questions, different judge instructions between runs,
> and the judge does not check answers against the documentation.
> My hypothesis is that the v2 excerpts were too short. Next test: 1,000 characters.

## 🚀 Quick start

```bash
git clone https://github.com/Khalidayaou/uv-docs-agent.git
cd uv-docs-agent
uv sync
# create a .env file containing GROQ_API_KEY=your_key
uv run --env-file .env jupyter notebook
```