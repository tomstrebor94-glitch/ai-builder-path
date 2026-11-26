# AI Builder Path

Self-paced daily projects that take you from Python foundations to shipping AI agents. Built in Cursor, tracked in this repo.

Work at your own pace. There are no week numbers and no deadlines — move faster or slower depending on your free time. Finish a day when you can explain the code, then start the next one.

## Phases

### Phase 1 — Python for AI builders

Files, dictionaries, functions, error handling, virtual environments, pandas, calling web APIs with `requests`, and simple command-line tools.

### Phase 2 — LLM fundamentals

Tokens, context windows, temperature, prompting patterns, structured JSON output, and the cost of each call. You'll build a CLI chatbot, then a transaction categoriser powered by an LLM.

### Phase 3 — APIs and tool use

The OpenAI and Anthropic SDKs, streaming, function calling, and wrapping your scripts in a small FastAPI service or a Streamlit app.

### Phase 4 — RAG

Embeddings, chunking, vector stores (Chroma, pgvector), retrieval quality, and citations. You'll build Q&A over your own documents, such as fund factsheets or regulatory PDFs.

### Phase 5 — Agents

The agent loop, tools, memory, planning, MCP servers, and when not to use an agent at all. You'll build a research agent and your own MCP tool.

### Phase 6 — Evaluation

Test sets, scoring the model with another LLM (LLM-as-judge), regression checks, and tracing. Every earlier project gets its own evals.

### Phase 7 — Context engineering and shipping

Context design, caching, guardrails, cost and latency tuning, and deployment. It ends with a capstone fintech AI tool you can show in interviews.

## How I learn

- I write the core logic myself.
- I use AI tools as a force multiplier for boilerplate, debugging, and review — not as a replacement for understanding.
- Every day ends with three "explain it back" questions.
- Once a week I do a no-AI rebuild of something small.

## Repo convention

Each day lives in its own folder:

```
day-NN-short-name/
  README.md    # what I built, what I learned, what confused me
  ...code
```

Progress is tracked in [PROGRESS.md](PROGRESS.md).

## What's kept out of git

Bank CSVs, API keys, and virtual environments are gitignored so they never get committed.

- `*.csv` — real transaction exports stay on your machine. Put a Monzo export in the day's folder locally; git will ignore it.
- `*.example.csv` is the exception. Sample files with clearly fake data (like Day 1's `sample_transactions.example.csv`) *are* committed so you can practise without real bank data.
- `.env` — API keys and other secrets.
- `.venv/` — your local virtual environment.
