# uv Documentation Agent

An AI agent that answers questions about [uv](https://github.com/astral-sh/uv) from its official documentation and cites its source.

**[Try the live app](https://uv-docs-agent-tzyvpkheqwgshmn7oorsbu.streamlit.app)** (it runs on a free quota, so it may be unavailable at times)

![The agent answering a question about development dependencies](assets/screenshot.png)

<details>
<summary>Another example: "How do I run a script?"</summary>

![Full answer about running a script with uv](assets/run-script.png)

</details>

## What it does

1. Downloads the Markdown files in `docs/` from `astral-sh/uv` (81 documents)
2. Splits them into 537 chunks (`size=2000`, `step=1000`)
3. Indexes the chunks with lexical search (minsearch)
4. Lets a language model call the search as a tool, then answer with a source link

Questions should be in English. Each question is answered on its own, without chat memory.

```mermaid
flowchart LR
    Q[Question] --> A[Agent: gpt-oss-20b on Groq]
    A <--> S[minsearch index of uv docs]
    A --> R[Answer with source]
```

## Run it locally

You need [uv](https://docs.astral.sh/uv/) and a [Groq API key](https://console.groq.com/keys).

```bash
git clone https://github.com/Khalidayaou/uv-docs-agent.git
cd uv-docs-agent/app
uv sync
echo "GROQ_API_KEY=your_key" > .env
uv run --env-file .env streamlit run app.py
```

For the command-line version: `uv run --env-file .env main.py`

## Project structure

| Path | Role |
|---|---|
| `app/ingest.py` | Download, chunk and index the docs |
| `app/search_tools.py` | Search tool used by the agent |
| `app/search_agent.py` | Model and instructions |
| `app/logs.py` | Record each interaction |
| `app/app.py`, `app/main.py` | Web and command-line interfaces |
| `eval/` | Evaluation notebooks and results |

## Evaluation

6 questions, scored "good" or "bad" by an LLM judge (`openai/gpt-oss-20b`).

| Version | Search settings | "good" answers |
|---|---|---|
| v1 | 1 search requested | 2/6 (33.3%) |
| v2 | up to 2 searches, 300-character excerpts | 1/6 (16.7%) |

v2 scored lower. My hypothesis is that 300 characters were too few to contain the answer.

**Limitations**

- Six questions are too few for a firm conclusion.
- The judge instructions differed between runs.
- The judge does not check answers against the documentation.
- The deployed app uses 3 results of 1,000 characters. **This configuration has not been evaluated yet.**

## What I learned

- Wording matters in lexical search: "development dependencies" found the right page, while "How do I add a development dependency?" missed it.
- Free API limits shape design choices, and those choices affect quality.
- A cited source still needs to be checked.

## Next steps

- Evaluate the deployed configuration on more questions
- Try splitting documents by Markdown headings